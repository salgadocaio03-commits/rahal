// Rahal, um deserto para viver do seu jeito. A arte foi feita no Blender.
// Luta no estilo Dark Souls: golpes com peso (mas rápidos), fôlego para tudo, rolamento com instante invulnerável,
// bloqueio que gasta fôlego, aparo no tempo certo, equilíbrio que quebra, travar a mira, golpe carregado e arco.
// Mochila em grade no estilo Kenshi, roupas que mudam o desenho, armas que aparecem na mão, menu do personagem,
// zoom em níveis inteiros, dia e noite, fome, sede e sono, bandidos, moradores, tarefas e saves.
// Controle de Xbox, teclado e mouse. Nenhum número na tela durante o jogo (só nos menus e no fps, F3).
import { criaFeridas, novaFerida } from './feridas.js?v=95';
import { criaJoca } from './joca.js?v=95';
import { criaCartas } from './cartas.js?v=95';
import { criaBolsos } from './bolsos.js?v=95';
import { criaMarcas } from './marcas.js?v=95';
import { criaRespeito } from './respeito.js?v=95';
import { criaEscolta } from './escolta.js?v=95';
import { criaVazio } from './vazio.js?v=95';
import { FERA_NOVA, gruposNovos, gruposDeLonge, jeito, quadroNovo } from './feras.js?v=95';
import { AGUADAS, PARADAS, LAGO, LUGARES_NOVOS, TINGE, pintaRegiao, naLaje, pertoDaEstrada } from './terras.js?v=95';
import { criaNitido, NO_TAMANHO } from './nitido.js?v=95';
import { REGIOES, naRegiao, regiaoEm } from './regioes.js?v=95';
import { ritmo, segundos, soma, DIA_S } from './relogio.js?v=95';
import { criaFim } from './fim.js?v=95';
import { E, A, ligaMouse, lePad, limpa, rotulo, tecla, letra, nome, troca, fisica, TROCA } from './entrada.js?v=95';
import { volumes, ligaSom, som as somBase, ambiente, musica, lado, estadoMusica, agua as somAgua, ecoa, abafa, vozDe, estadoSom } from './som.js?v=95';
import { ENCRUZILHADA, MW, MH, VW0, VH0, descobreSub, folhaDoMapa, GWS, GHS, LUGAR, montaMundo, empurra, contaPasso, descobre, CEL, GW, GH, entre, MINERIO, estica, K, TUNEL, dentroTunel, CASAS, casaEm, MURALHA, noBranco, naFenda, fendaN, fendaS, BRANCO, BRANCO2 } from './mundo.js?v=95';
import { SALAS, SALAS_E_CASAS } from './mundo.js?v=95';
import { criaCarrega } from './carrega.js?v=95';
import { criaCativos } from './cativos.js?v=95';
import { criaCavar } from './cavar.js?v=95';
import { criaCompanhia, passoDoPeso } from './companhia.js?v=95';
import { EFS_SORTE, precoVendaIt, armaDe as armaDoItem, LENDARIAS, FLECHAS, flechasNa, ITENS, LOJAS, ICONE, ICONE_P, novoCorpo, novoPreso, trocaMochila, guarda, guardaIt, tira, conta, tem, pesoTotal, cargaMax, arma, armaId, defesa, solDe, frioDe, lentidao, novoItem, novaGrade, sorteia, nomeIt, novaLendaria, EFEITOS, serIt, desIt, fioDe, LUGAR_DA_LOJA, fatorDe, precoIt, aguaMax, veste, escudoNoBraco, semRosto, armasAVista, sempreTem } from './itens.js?v=95';
import { monteDeTerra, criaUtensilios } from './utensilios.js?v=95';
import { criaHabilidades } from './habilidades.js?v=95';
import { criaVitrine, LOJA_POR_DENTRO } from './vitrine.js?v=95';
import { PN, abrePainel, fechaPainel, painelPasso, desenha as desenhaPainel, novaLoja } from './painel.js?v=95';
import { criaEstradas, LUTADORES } from './estradas.js?v=95';
import { criaDonos, LUTA_DONOS } from './donos.js?v=95';
import { criaCanions } from './canions.js?v=95';
import { criaImersao } from './imersao.js?v=95';
import { criaProsa } from './prosa.js?v=95';
import { criaSegredo, FALAS, PARES } from './segredo.js?v=95';
import { criaRivais } from './rivais.js?v=95';
import { criaDinheiro } from './dinheiro.js?v=95';
import { criaVilaPedra, PROSA_VILA, DICA_VILA, LUTA_VILA, CIDA, CURRAL } from './vilapedra.js?v=95';
import { criaCobre, LUTA_VELHA } from './cobre.js?v=95';
import { LEND_DE } from './vidaitens.js?v=95';
import { criaVidas, LUTA_VIDAS, MERCS_VIDAS, QUADRO_VIDAS, PROSA_VIDAS, DICA_VIDAS, CARGA_VIDAS, FERA_VIDAS, CURRAIS } from './vidas.js?v=95';
import { criaPovo, PROSA_POVO } from './povo.js?v=95';
import { criaCinzas, LUTA_CINZAS, PROSA_CINZAS } from './cinzas.js?v=95';
import { criaDestino } from './destino.js?v=95';
import { criaArca, LUTA_ARCA, PROSA_ARCA, FONTE } from './arca.js?v=95';
import { criaVerde, LUTA_VERDE, PROSA_VERDE } from './verde.js?v=95';
import { criaDunas, PROSA_DUNAS } from './dunas.js?v=95';
import { criaSalNorte, PROSA_SALNORTE } from './salnorte.js?v=95';
import { peloPier, BARBEARIAS, ONDE_MEC } from './fora.js?v=95';
import { criaComercio } from './comercio.js?v=95';
import { criaFaccoes, LUTA_FAC, FAC as FACCAO } from './faccoes.js?v=95';
import { criaTempera, BANHOS } from './tempera.js?v=95';
import { criaSaber, motivo, completa } from './saber.js?v=95';
import { criaCenas, QUEM as QUEM_CENAS } from './cenas.js?v=95';
import { criaSolo, LUTA_SOLO, UNICOS, ENCAIXES } from './solo.js?v=95';
import { FUNDO, noFundo } from './fundo.js?v=95';
import { VILAS, nasVilas } from './vilas.js?v=95';
import { criaBiomas } from './biomas.js?v=95';
import { criaBase } from './base.js?v=95';
import { criaEmboscada, LUTA_ESTRADA } from './emboscada.js?v=95';
import * as ARTE from './arte.js?v=95';
import { criaFogos } from './fogos.js?v=95';
import * as HEROI from './heroi.js?v=95';
import { criaMembros } from './membros.js?v=95';
import * as SAVE from './salvar.js?v=95';
import * as AP from './aparencia.js?v=95';
import * as RET from './retrato.js?v=95';
import { criaCriacao } from './criacao.js?v=95';
import { criaPessoal } from './pessoal.js?v=95';
import { PAGINAS, PAGINA, imagemDe, estiloImagem, ABERTURA, urlRetrato, urlSimbolo } from './historia.js?v=95';
import * as SEMNET from './offline.js?v=95';
// as letras precisam estar prontas antes de desenhar texto no canvas (balões e mapa)
await Promise.all(['500 16px "Alegreya Sans"', '400 16px "Alegreya Sans"', '600 16px "Cinzel"', '700 16px "Cinzel"'].map(f => document.fonts.load(f).catch(() => null)));

const $ = id => document.getElementById(id);
const DEV = location.hash.includes('dev');
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const R = Math.random;
// som com posição: som.em(x).acerto() toca do lado da tela onde a coisa está
let camRef = null;
const som = new Proxy(somBase, { get: (o, k) => k === 'em' ? x => { lado(camRef ? ((x - camRef.x) / (camRef.w / 2) - 1) * 0.75 : 0); return new Proxy(o, { get: (o2, k2) => (...a) => { o2[k2](...a); lado(0); } }); } : o[k] });

// ---------- arte ----------
async function carrega(src) { const i = new Image(); i.src = src; await i.decode(); return i; }
const FOLHAS = { cao: 'arte/cao', hiena: 'arte/hiena', couraca: 'arte/couraca', escamado: 'arte/escamado', andarilho: '../desenhos/folha', zuleica: 'arte/zuleica', celeste: 'arte/celeste', bandido: 'arte/bandido', calango: 'arte/calango', raposa: 'arte/raposa', fucador: 'arte/fucador', corcunda: 'arte/corcunda', garapa: 'arte/garapa', casco: 'arte/casco' };
const cen = await fetch('arte/cenario.json?v=95').then(r => r.json());
{ const n = await fetch('arte/nitido/cenario.json?v=95').then(r => r.json()); for (const k of NO_TAMANHO) cen.pecas[k] = n.pecas[k]; }   // as sete que já vêm no tamanho certo
const ARMAS_INFO = await fetch('../desenhos/armas/armas.json?v=95').then(r => r.json());
const EXTRAS_INFO = await fetch('../desenhos/armas/extras.json?v=95').then(r => r.json());
const IMG = {}, FOLHA = {}, ARMA_IMG = {};
let MEMB = null;   // perder um braço ou uma perna (membros.js); criado depois de FER
// o protagonista é montado em camadas (heroi.js): as raças que têm as folhas próprias
const RACAS_HEROI = ['andarilho', 'escamado', 'casco'];
// passada: quanto o pé apoiado anda na tela a cada quadro (medido no Blender, por direção). A animação avança pela
// distância andada, então o pé fica parado no chão em vez de escorregar.
const PASSADA = (() => {
  const lado = EXTRAS_INFO.ancoras.direita, med = pre => {   // de lado, o pé anda só na horizontal: é a passada de verdade
    let mn = 1e9, mx = -1e9;
    for (let i = 1; i <= 8; i++) for (const k of ['pe', 'pd']) { mn = Math.min(mn, lado[pre + i][k][0]); mx = Math.max(mx, lado[pre + i][k][0]); }
    return (mx - mn) / 4;
  };
  const P = med('passo'), C = med('corre');
  // a câmera vê o chão achatado pela metade na vertical: a passada na tela muda com a direção
  return EXTRAS_INFO.linhas.map((l, i) => { const a = i * Math.PI / 4, k = Math.hypot(Math.sin(a), 0.5 * Math.cos(a)); return { passo: P * k, corre: C * k }; });
})();
// quadros em que cada pé toca o chão (o pé mais à frente): esquerdo e direito
const PISA = { pe: 2, pd: 6 };
// a passada quadro a quadro: em cada quadro, quanto o pé apoiado anda para trás (o Blender não anda por igual: no meio
// do passo o pé quase não se move). O quadro dura o tempo do corpo andar isso, e o pé fica colado no chão.
// apoio[i] diz qual pé está no chão naquele quadro ('pe' esquerdo, 'pd' direito)
const PASSO_Q = EXTRAS_INFO.linhas.map((l, li) => {
  const A = EXTRAS_INFO.ancoras[l], a = li * Math.PI / 4, ux = Math.sin(a), uy = Math.cos(a), r = {};
  for (const pre of ['passo', 'corre']) {
    const d = [], apoio = [];
    for (let i = 1; i <= 8; i++) {
      const j = i % 8 + 1, tras = k => -((A[pre + j][k][0] - A[pre + i][k][0]) * ux + (A[pre + j][k][1] - A[pre + i][k][1]) * uy);
      const e = tras('pe'), dd = tras('pd');
      d.push(Math.max(2, e, dd)); apoio.push(e >= dd ? 'pe' : 'pd');
    }
    r[pre] = d; r[pre + 'Apoio'] = apoio; r[pre + 'Med'] = d.reduce((s, v) => s + v, 0) / 8;
  }
  return r;
});
const EXTRA = { info: EXTRAS_INFO, fw: EXTRAS_INFO.quadro[0], fh: EXTRAS_INFO.quadro[1], ox: EXTRAS_INFO.pes[0], oy: EXTRAS_INFO.pes[1],
  col: Object.fromEntries(EXTRAS_INFO.colunas.map((c, i) => [c, i])) };
// As folhas antigas (de antes dos desenhos com o dobro dos pixels) são só a reserva: ninguém baixa nem abre uma sem precisar.
// Quem pede .img antes de ela chegar recebe o VAZIO, um desenho transparente que não se guarda em lugar nenhum.
const VAZIO = document.createElement('canvas'); VAZIO.width = VAZIO.height = 1;
function reserva(F, src) { let img = null, indo = false; return Object.defineProperty(F, 'img', { get() { if (!indo) { indo = true; carrega(src).then(i => (img = i)).catch(() => {}); } return img || VAZIO; } }); }
const NITIDA = {};   // as armas, os chapéus e a capa com o dobro dos pixels
await Promise.all([
  ...[...Object.keys(ARMAS_INFO), 'extras'].map(n => Promise.all([fetch('arte/armas/' + n + '.json?v=95').then(r => r.json()), ARTE.abreImagem('arte/armas/' + n + '.png?v=95')])
    .then(([i, img]) => { NITIDA[n] = { nome: n, img, d: i.dens, ox: i.pes[0], oy: i.pes[1], q: i.quadros, col: Object.fromEntries(i.colunas.map((c, k) => [c, k])) }; }).catch(() => {})),
  ...Object.keys(cen.pecas).map(n => ARTE.abreImagem('arte/' + (NO_TAMANHO.includes(n) ? 'nitido/' : '') + n + '.png?v=95').then(i => (IMG[n] = i))),
  ...Object.entries(FOLHAS).map(async ([n, cam]) => {
    const info = await fetch(cam + '.json?v=95').then(r => r.json());
    FOLHA[n] = reserva({ info, fw: info.quadro[0], fh: info.quadro[1], ox: info.pes[0], oy: info.pes[1], col: Object.fromEntries(info.colunas.map((c, i) => [c, i])) }, cam + '.png?v=95');
  }),
]);
reserva(EXTRA, '../desenhos/armas/extras.png?v=95');
for (const [n, inf] of Object.entries(ARMAS_INFO)) ARMA_IMG[n] = reserva({ fw: inf.quadro[0], fh: inf.quadro[1], ox: inf.pes[0], oy: inf.pes[1], col: Object.fromEntries(inf.colunas.map((c, i) => [c, i])) }, '../desenhos/armas/' + n + '.png?v=95');
// v66: as folhas dos itens novos só vêm quando alguém por perto usa um deles
const ARMA_NOVA = new Set(['funda', 'corrente', 'soqueira', 'furador', 'facasGemeas', 'arpao', 'zarabatana', 'boleadeira', 'pa', 'escudo', 'extras2', 'pa_cava', 'picareta_cava', 'arcoLongo', 'besta', 'cintoFacas', 'extras3', 'extras4', 'extrasPerto', 'extrasAgacha', 'extrasPertoAgacha', 'extras2Agacha', 'extras3Agacha', 'extras4Agacha', 'arcoChifre', 'arcoCipo', 'arcoMola', 'arcoMastro', 'arcoOsso', 'arcoEspinha', 'arcoRaio']), PEDIDA_N = new Set();
function folhaNova(n) {
  if (!ARMA_NOVA.has(n)) return null;
  if (!PEDIDA_N.has(n)) {
    PEDIDA_N.add(n);
    Promise.all([fetch('arte/armas/' + n + '.json?v=95').then(r => r.json()), ARTE.abreImagem('arte/armas/' + n + '.png?v=95')])
      .then(([i, img]) => { NITIDA[n] = { nome: n, img, d: i.dens, ox: i.pes[0], oy: i.pes[1], q: i.quadros, col: Object.fromEntries(i.colunas.map((c, k) => [c, k])) }; }).catch(() => PEDIDA_N.delete(n));
  }
  return NITIDA[n] || null;
}
// desenha uma peça (arma na mão ou extra) com os pés de quem usa em (x, y)
// v60: peças da cabeça que são outra com a cor trocada (um quadro por direção, tingido uma vez e guardado)
const OUTRA_COR = { capaceteF: ['capacete', 'brightness(.62) sepia(.35) saturate(1.3)'], elmoD: ['capacete', 'sepia(1) saturate(3.2) brightness(1.15)'], veuB: ['capuz', 'saturate(.08) brightness(3.2)'], chapeuSal: ['chapeu', 'sepia(.35) saturate(.75) brightness(1.75)'] }, TINTO = new Map();
function pecaTingida(cx, nome, de, filtro, linha, x, y) {
  const N = NITIDA.extras, d = N ? N.d : 1, k = nome + linha + '|' + d; let t = TINTO.get(k);
  if (!t) { t = document.createElement('canvas'); t.width = t.height = 260 * d; const c2 = t.getContext('2d'); c2.filter = filtro; c2.scale(d, d); poePeca(c2, 'extras', de, linha, 130, 220); if (N || EXTRA.img !== VAZIO) TINTO.set(k, t); }
  cx.drawImage(t, x - 130, y - 220, 260, 260);
}
function poePeca(cx, nome, q, linha, x, y) {
  if (nome === 'extras' && OUTRA_COR[q]) return pecaTingida(cx, q, ...OUTRA_COR[q], linha, x, y);
  const N = NITIDA[nome];
  if (N) { const r = N.q[linha + ',' + N.col[q]]; if (r) { const c = ARTE.recorta(N.img, r[0], r[1], r[2], r[3]); cx.drawImage(c || N.img, c ? 0 : r[0], c ? 0 : r[1], r[2], r[3], x + (r[4] - N.ox) / N.d, y + (r[5] - N.oy) / N.d, r[2] / N.d, r[3] / N.d); } return; }
  const A = nome === 'extras' ? EXTRA : ARMA_IMG[nome];
  if (A && A.col[q] !== undefined) cx.drawImage(A.img, A.col[q] * A.fw, linha * A.fh, A.fw, A.fh, x - A.ox, y - A.oy, A.fw, A.fh);
}
const cor = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const AREIA = cen.areia.map(cor), SAL = cen.sal.map(cor);
$('carregaTxt').textContent = 'Pintando o deserto...';
await new Promise(r => setTimeout(r, 30));
const M = montaMundo(cen, IMG, AREIA, SAL);
// as construções no dobro da resolução: chegam quando estão perto, no lugar das pequenas
const NIT = criaNitido({ cen, IMG, TINGE, pintaRegiao, tela: { get dens() { return TELA.dens || 1; } } });
M.fogos = [M.fogueira, M.fogueiraCidade, M.fogoVila, M.fogoTunel, M.fogoFendas, M.fogoRaspagem, M.donos.fogo];   // as fogueiras acesas (as que você monta entram aqui)
while (M.chao.prepara(LUGAR.poco.x, LUGAR.poco.y, 1, 1000));   // o chão do começo já sai pintado
$('carregando').remove();

// ---------- roupas mudam o desenho: troca as cores da folha (5 tons e o contorno de cada material) ----------
function hsv(r, g, b) {
  const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
  let h = 0;
  if (d) h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4;
  return [((h / 6) % 1 + 1) % 1, mx ? d / mx : 0, mx];
}
function rgbDe(h, s, v) {
  const i = Math.floor(h * 6), f = h * 6 - i, p = v * (1 - s), q = v * (1 - f * s), t = v * (1 - (1 - f) * s);
  return [[v, t, p], [q, v, p], [p, v, t], [p, q, v], [t, p, v], [v, p, q]][i % 6];
}
// a mesma rampa do Blender: sombra puxada para o violeta, luz puxada para o amarelo
// valor, saturação e puxada de matiz de cada tom: os 5 das folhas antigas e os 7 das novas (iguais aos do Blender)
const TONS5 = [[0.52, 1.18, 0.06], [0.74, 1.10, 0.03], [1, 1, 0], [1.17, 0.88, -0.025], [1.33, 0.72, -0.045]];
const TONS7 = [[0.40, 1.22, 0.075], [0.56, 1.16, 0.055], [0.76, 1.08, 0.028], [1, 1, 0], [1.12, 0.92, -0.018], [1.24, 0.82, -0.034], [1.40, 0.66, -0.05]];
function rampa(hex, mul = 1, n = 5) {
  const [r, g, b] = cor(hex).map(v => clamp(v * mul, 0, 255) / 255), [h, s, v] = hsv(r, g, b);
  return (n === 7 ? TONS7 : TONS5).map(([kv, ks, kh]) => {
    const alvo = kh > 0 ? 0.72 : 0.14, dh = ((alvo - h + 0.5) % 1 + 1) % 1 - 0.5;
    const hh = s > 0.05 ? ((h + dh * Math.abs(kh) * 4) % 1 + 1) % 1 : h;
    return rgbDe(hh, Math.min(1, s * ks), Math.min(1, v * kv)).map(x => Math.round(x * 255));
  });
}
function mapaDeCores(pal, trocas) {
  const mapa = new Map(), k = c => (c[0] << 16) | (c[1] << 8) | c[2];
  for (const [mat, v] of Object.entries(trocas)) {
    if (!pal[mat] || mat[0] === '_') continue;
    const [base, mul] = v;
    const velhos = pal[mat].map(cor), novos = base[0] === '=' ? (pal[base.slice(1)] || pal[mat]).map(cor) : rampa(base, mul, velhos.length);
    velhos.forEach((c, i) => mapa.set(k(c), novos[i]));
    for (const e of [0.62, 0.42]) mapa.set(k(velhos[0].map(v => Math.floor(v * e))), novos[0].map(v => Math.floor(v * e)));
  }
  return mapa;
}
function tinge(d, mapa) {
  for (let i = 0; i < d.length; i += 4) {
    if (!d[i + 3]) continue;
    const n = mapa.get((d[i] << 16) | (d[i + 1] << 8) | d[i + 2]);
    if (n) { d[i] = n[0]; d[i + 1] = n[1]; d[i + 2] = n[2]; }
  }
}
// Um quadro de alguém com a roupa tingida: { img, x, y } (de onde copiar). Só o quadro que aparece é pintado, e os que não
// aparecem há mais tempo são descartados. (Antes cada roupa guardava uma folha inteira de 44 MB, e a memória só crescia.)
const QUADROS = new Map(), QUADROS_MAX = 900, MAPAS = new Map();
let RASCUNHO = null;
function quadroComRoupa(nome, trocas, col, linha) {
  const F = FOLHA[nome], pal = F.info.paleta, x = col * F.fw, y = linha * F.fh; if (F.img === VAZIO) return { img: VAZIO, x: 0, y: 0 };
  if (!pal || !Object.keys(trocas).length) return { img: F.img, x, y };
  const roupa = nome + JSON.stringify(trocas), chave = roupa + '|' + col + ',' + linha;
  let q = QUADROS.get(chave);
  if (q) { QUADROS.delete(chave); QUADROS.set(chave, q); return q; }   // volta para o fim da fila: foi usado agora
  let mapa = MAPAS.get(roupa);
  if (!mapa) MAPAS.set(roupa, mapa = mapaDeCores(pal, trocas));
  let c = null;
  if (QUADROS.size >= QUADROS_MAX) { const [velha, v] = QUADROS.entries().next().value; QUADROS.delete(velha); c = v.img; }
  if (!c) c = document.createElement('canvas');
  c.width = F.fw; c.height = F.fh;
  if (!RASCUNHO) RASCUNHO = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  if (RASCUNHO.canvas.width !== F.fw || RASCUNHO.canvas.height !== F.fh) { RASCUNHO.canvas.width = F.fw; RASCUNHO.canvas.height = F.fh; }
  RASCUNHO.clearRect(0, 0, F.fw, F.fh); RASCUNHO.drawImage(F.img, x, y, F.fw, F.fh, 0, 0, F.fw, F.fh);
  const im = RASCUNHO.getImageData(0, 0, F.fw, F.fh); tinge(im.data, mapa);
  c.getContext('2d').putImageData(im, 0, 0);
  q = { img: c, x: 0, y: 0 }; QUADROS.set(chave, q);
  return q;
}
// as cores da roupa de quem usa a folha vestida comum
function trocasDaRoupa(corpo) {
  const t = {}, it = s => corpo.eq[s] && ITENS[corpo.eq[s].id];
  if (it('tronco')) t.camisa = [corpo.eq.tronco.cor || it('tronco').cor, 1];
  if (it('pernas') && corpo.eq.pernas.id !== 'tanga') { const c = it('pernas').cor; Object.assign(t, { camo1: [c, 1], camo2: [c, 1.12], camo3: [c, 0.8], camo4: [c, 0.92] }); }
  if (it('pes')) t.bota = [it('pes').cor, 1];
  return t;
}

// ---------- tela e zoom (níveis inteiros, como no jogo principal) ----------
const cv = $('tela'), g = cv.getContext('2d');
const LONGE = 2 / 3;   // o zoom mais longe: uma vez e meia mais mundo para cada lado (só ao ar livre; dentro de casa e no túnel a câmera para no 1)
const TELA = { esc: 2, zoom: innerHeight < 820 ? 1 : 2, dentro: false };   // tela baixa começa um passo mais longe: no 2 só cabia a pessoa
let VW = 960, VH = 540;
const noite = document.createElement('canvas'), ng = noite.getContext('2d');
const luzQ = document.createElement('canvas'), lg = luzQ.getContext('2d');   // v58: a cor da luz, num quadro de um quarto do tamanho
const zoomMax = () => Math.max(1, Math.min(4, Math.floor(Math.min(innerWidth / 400, innerHeight / 240))));
function ajusta() {
  TELA.esc = clamp(TELA.zoom, TELA.dentro ? 1 : LONGE, zoomMax());
  VW = Math.floor(innerWidth / TELA.esc + 0.001); VH = Math.floor(innerHeight / TELA.esc + 0.001);
  // cada pixel do mundo vira DENS pixels da tela: o cenário fica igual, e a gente com o dobro dos pixels aparece inteira
  TELA.dens = TELA.leve ? 1 : TELA.esc === 3 ? 3 : TELA.esc > 1 ? 2 : 1;   // leve: opção "Personagens nítidos" desligada, para computador sem placa de vídeo
  cv.width = VW * TELA.dens; cv.height = VH * TELA.dens; g.setTransform(TELA.dens, 0, 0, TELA.dens, 0, 0);
  cv.style.width = VW * TELA.esc + 'px'; cv.style.height = VH * TELA.esc + 'px';
  $('palco').style.width = innerWidth + 'px'; $('palco').style.height = innerHeight + 'px';
  noite.width = Math.ceil(VW / 4) + 1; noite.height = Math.ceil(VH / 4) + 1; luzQ.width = noite.width; luzQ.height = noite.height;
  cv.style.imageRendering = TELA.esc < 1 ? 'auto' : '';   // encolhido, o navegador faz a média dos pixels; do 1 para cima, pixel vivo
  g.imageSmoothingEnabled = false;
}
addEventListener('resize', ajusta); ajusta();
ligaMouse(cv, TELA);
E.aoUsar = ligaSom;
function mudaZoom(d) {
  const antes = TELA.esc;
  const novo = clamp(d > 0 ? Math.floor(antes + 1.001) : antes > 1 ? antes - 1 : LONGE, TELA.dentro ? 1 : LONGE, zoomMax());
  if (novo === antes) return false;
  TELA.zoom = novo;
  const cx = cam.x + VW / 2, cy = cam.y + VH / 2;
  ajusta(); cam.x = cx - VW / 2; cam.y = cy - VH / 2;
  return true;
}

// ---------- direção: 0 = baixo, 1 = baixo-direita ... 7 = baixo-esquerda (as linhas da folha) ----------
// ângulo "a" medido no chão achatado: a = atan2(dx, dy * 1.6); o vetor de frente é (sin a, cos a)
const angDe = (dx, dy) => Math.atan2(dx, dy * 1.6);
const dirDe = a => ((Math.round(a / (Math.PI / 4)) % 8) + 8) % 8;
const dist = (a, b) => Math.hypot(a.x - b.x, (a.y - b.y) * 1.6);
const difAng = (a, b) => { let d = (b - a) % (2 * Math.PI); if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; return d; };

// ---------- quem luta (o jogador e os bandidos usam as mesmas regras) ----------
function lutador(nome, folha, x, y, extra = {}) {
  return { nome, folha, x, y, vx: 0, vy: 0, ang: 0, dir: 0, ph: 0, anda: false, correndo: false, vida: 1, sangra: 0, fol: 1, folPausa: 0,
    equil: 1, equilMax: 1, estado: 'livre', acao: null, bloqueando: false, blT: 0, ifr: 0, caido: false, oculto: false, aberto: 0,
    corpo: null, ...extra };
}
// v47: as cunhas do jogador são um item na mochila. corpo.cunhas continua valendo (lê e muda a pilha), então o resto do
// código que soma e tira cunhas segue igual. Se não couber, o que sobra cai no chão.
function moedasNaMochila(c) {
  const d = Object.getOwnPropertyDescriptor(c, 'cunhas'), n = d && !d.get ? d.value || 0 : 0;
  delete c.cunhas;
  Object.defineProperty(c, 'cunhas', { configurable: true, enumerable: true,
    get() { return conta(this.grade, 'cunha'); },
    set(v) {
      const d = Math.max(0, Math.round(v)) - conta(this.grade, 'cunha');
      if (d < 0) tira(this.grade, 'cunha', -d);
      else if (d > 0) { const sobra = guarda(this.grade, 'cunha', d); if (sobra > 0 && typeof largaChao === 'function') { largaChao('cunha', sobra); aviso('A mochila está cheia: as cunhas que não couberam caíram no chão.', 3); } }
    } });
  if (n > 0) c.cunhas = n;
  return c;
}
const eu = lutador('eu', 'andarilho', 0, 0, { raca: 'humano', agachado: false, cansado: false, need: { fome: 0, sede: 0, sono: 0 }, corpo: moedasNaMochila(novoPreso()), alvoMouse: null, quer: null, trava: null, buffer: null });
// ---------- as raças: humanos e Escamados (gente-lagarto do sal) ----------
const RACAS = {
  humano: { nome: 'Humano', folha: 'andarilho', desc: 'Gente do deserto. Dorme menos e aguenta melhor as noites frias.', sede: 1, sono: 0.85, folNoite: 1 },
  escamado: { nome: 'Escamado', folha: 'escamado', desc: 'Gente-lagarto do sal: o sol quase não seca a garganta, mas a noite fria pesa no corpo.', sede: 0.7, sono: 1, folNoite: 0.65 },
  // v49: os Cascos, gente de chapa das naves de antes da Secagem. Não comem, não bebem, não sangram e não saram sozinhos.
  casco: { nome: 'Casco', folha: 'casco', desc: 'Gente de chapa e engrenagem, das naves de antes da Secagem. Não come, não bebe e não sangra: vive de óleo e de descanso, e só sara com conserto. Forte e pesado, ferve no sol do meio-dia.', sede: 1, sono: 0.7, folNoite: 1, maquina: true },
};
const raca = () => RACAS[eu.raca] || RACAS.humano;
// 31/12/2026: o corpo que você criou (aparencia.js). Save de antes disso: eu.cara.antiga, com o desenho de sempre até você passar no barbeiro
const corpoEu = () => (eu.cara && !eu.cara.antiga ? AP.corpoDe(eu.cara) : eu.folha);
const ehMaquina = o => !!(o && (o.maquina || o === eu && raca().maquina));   // v49: Casco (o jogador ou um selvagem)
const npc = (nome, folha, x, y, extra = {}) => lutador(nome, folha, x, y, { npc: true, ...extra });
const zuleica = npc('Zuleica', 'zuleica', LUGAR.onibus.x + 150, LUGAR.onibus.y + 104, { usa: 'zuleica', alcance: 120 });
const celeste = npc('Dona Celeste', 'celeste', LUGAR.cisterna.x + 160, LUGAR.cisterna.y + 70, { usa: 'celeste', alcance: 120,
  rotina: [[LUGAR.cisterna.x + 160, LUGAR.cisterna.y + 70], [LUGAR.cisterna.x - 10, LUGAR.cisterna.y + 70], [LUGAR.cisterna.x + 225, LUGAR.cisterna.y + 10]], prox: 0, espera: 20 });
const FE = LUGAR.ferrugem;
const ROUPA_FERRUGEM = { camisa: ['#9a5226', 1], camo1: ['#3e3a34', 1], camo2: ['#4a463e', 1], camo3: ['#2e2b26', 1], camo4: ['#38342e', 1], cabelo: ['#1e1612', 1], mochila: ['#4e4234', 1] };
const armeiro = npc('Mestre Ruço', 'andarilho', FE.x + 30, FE.y + 70, { usa: 'armeiro', alcance: 120, roupa: { ...ROUPA_FERRUGEM, cabelo: ['#8e8a84', 1] } });
const corpoDeGuarda = (arma, cab) => { const c = novoCorpo(); c.eq.arma1 = novoItem(arma); c.eq.mochila = null; c.grade.l = []; if (cab) c.eq.cabeca = novoItem(cab); return c; };
const guardas = [[FE.x - 120, FE.y + 150], [FE.x + 200, FE.y + 150]].map(([x, y], i) => npc('Guarda da Ferrugem', 'andarilho', x, y, { usa: 'guarda', alcance: 110, roupa: ROUPA_FERRUGEM, n: i, guarda: true, vidaMax: 2.4, equilMax: 1.6, equil: 1.6, corpo: corpoDeGuarda('lanca') }));
// ---------- o Ponto Final: o bar, as três barracas e a gente da cidade ----------
const PF = LUGAR.cidade, BAR = M.bar, BARR = M.barracas;
const cid = (id, nome, folha, x, y, extra = {}) => npc(nome, folha, x, y, { usa: 'cidadao', id, alcance: 115, ...extra });
const chapeu = id => { const c = novoCorpo(); c.eq.arma1 = null; c.eq.mochila = null; c.grade.l = []; if (id) c.eq.cabeca = novoItem(id); return c; };
// mercenários do bar: cada um briga de um jeito. Contrato de três dias, um de cada vez.
const MERCS = [
  { id: 'ravi', nome: 'Ravi Lança-Longa', folha: 'andarilho', arma: 'lanca', estilo: 'lanca', preco: 80, x: BAR.x + 380, y: BAR.y + 40, cab: 'lenco',
    roupa: { camisa: ['#7a3e2e', 1], cabelo: ['#1a1210', 1] }, desc: 'Lança comprida: fica longe, cutuca e recua. Bom contra quem vem correndo.' },
  { id: 'brita', nome: 'Brita do Escudo', folha: 'zuleica', arma: 'espada', estilo: 'guarda', preco: 95, ela: true, x: BAR.x - 400, y: BAR.y + 60, cab: 'capacete',
    roupa: { camisa: ['#4a5a3a', 1], cabelo: ['#6a2e1a', 1] }, desc: 'Segura a pancada no braço e bate na volta. Chama a briga para ela.' },
  { id: 'pequi', nome: 'Pequi, o arqueiro', folha: 'escamado', arma: 'arco', estilo: 'arco', preco: 88, x: BAR.x + 150, y: BAR.y + 300, cab: 'chapeu',
    roupa: { camisa: ['#5a6a3a', 1], pele: ['#8a9a5a', 1], escamas: ['#6a7a40', 1] }, desc: 'Atira de longe e foge de briga de perto. Não gasta suas flechas.' },
  CIDA,   // na Vila na Pedra (vilapedra.js): trança corda, sobe em tudo e briga mal
  ...MERCS_VIDAS,   // um em cada região viva (vidas.js)
];
const BARBEIROS = [
  ['navalha', 'Seu Navalha', BARBEARIAS.navalha.x, BARBEARIAS.navalha.y, { raca: 'humano', rosto: 4, nariz: 3, pele: 5, cabelo: 5, cabCor: 9, barba: 2, idade: 2, sobr: 2, altura: 5, porte: 2, voz: 1 }, { tronco: 'colete', pernas: 'calca', pes: 'botas' }],
  ['tesoura', 'Nica Tesoura', BARBEARIAS.tesoura.x, BARBEARIAS.tesoura.y, { raca: 'humano', corpo: 1, rosto: 2, pele: 8, cabelo: 18, cabCor: 0, mecha: 2, orelha: 2, tat: 2, tinta: 1, boca: 1, voz: 3, altura: 3 }, { tronco: 'camisaCarga', pernas: 'calcaAzul', pes: 'botas' }],
  ['lixa', 'Osk da Lixa', BARBEARIAS.lixa.x, BARBEARIAS.lixa.y, { raca: 'escamado', pele: 7, barriga: 2, rosto: 1, cabelo: 6, cabCor: 3, mancha: 2, manCor: 2, olho: 0, orelha: 1, voz: 1 }, { tronco: 'jaqueta', pernas: 'calca', pes: 'botas' }],
].map(([id, nome, x, y, cara, eq]) => { const c = chapeu(null); c.camadas = true; for (const s in eq) c.eq[s] = novoItem(eq[s]); return cid(id, nome, { humano: 'andarilho', escamado: 'escamado' }[cara.raca], x, y, { barbeiro: true, cara: AP.arruma({ ...AP.padrao(cara.raca), ...cara }), corpo: c }); });
// 01/01/2027: cinco moradores com braço ou perna mecânica (as falas em mecanicos.js, a regra em membros.js), desenhados com as mesmas peças
const MECANICOS = [
  ['custodia', 'Custódia', { raca: 'humano', corpo: 1, rosto: 3, nariz: 2, pele: 6, cabelo: 12, cabCor: 2, idade: 2, porte: 2, altura: 4, voz: 1 }, { tronco: 'camisaCarga', pernas: 'calcaCarga', pes: 'botas' }, { perna: { l: 'e', p: 'sucata' } }],
  ['legua', 'Meia-Légua', { raca: 'humano', rosto: 1, nariz: 4, pele: 4, cabelo: 3, cabCor: 9, barba: 3, idade: 2, porte: 0, altura: 6, voz: 2 }, { tronco: 'colete', pernas: 'calcaAzul', pes: 'botas', mochila: 'mochCouro' }, { perna: { l: 'd', p: 'pau' } }],
  ['zulmira', 'Zulmira', { raca: 'humano', corpo: 1, rosto: 5, nariz: 1, pele: 9, cabelo: 8, cabCor: 0, porte: 2, altura: 6, voz: 3 }, { tronco: 'camisaCarga', pernas: 'calca', pes: 'botasCano' }, { braco: { l: 'e', p: 'oficina' } }],
  ['heloisa', 'Heloísa', { raca: 'humano', corpo: 1, rosto: 0, nariz: 0, pele: 1, cabelo: 15, cabCor: 6, boca: 2, porte: 0, altura: 5, voz: 2 }, { tronco: 'tunica', pernas: 'calca', pes: 'sandaliaDuna' }, { braco: { l: 'e', p: 'arca' } }],
  ['issk', 'Issk, o Gancho', { raca: 'escamado', pele: 3, barriga: 1, rosto: 2, cabelo: 2, cabCor: 1, mancha: 1, manCor: 1, olho: 2, voz: 2 }, { tronco: 'jaqueta', pernas: 'calca', pes: 'botas' }, { braco: { l: 'e', p: 'pau' } }],
].map(([id, nome, cara, eq, membros]) => { const c = chapeu(null), { x, y } = ONDE_MEC[id]; c.camadas = true; for (const s in eq) c.eq[s] = novoItem(eq[s]); return cid(id, nome, { humano: 'andarilho', escamado: 'escamado' }[cara.raca], x, y, { membros, cara: AP.arruma({ ...AP.padrao(cara.raca), ...cara }), corpo: c }); });
// 02/01/2027: gente fazendo o que você também pode fazer (cenas.js)
const GENTE_CENA = QUEM_CENAS.map(([id, nome, cara, eq, x, y]) => { const c = chapeu(null); c.camadas = true; for (const s in eq) c.eq[s] = novoItem(eq[s]); return cid(id, nome, 'andarilho', x, y, { cara: AP.arruma({ ...AP.padrao(cara.raca), ...cara }), corpo: c }); });
const LEVA_PRESO = [cid('guardaC', 'Guarda da Ferrugem', 'andarilho', 0, 0, { oculto: true, arte: 'guarda_ferrugem', roupa: ROUPA_FERRUGEM, corpo: corpoDeGuarda('lanca') }), cid('presoC', 'O preso', 'andarilho', 0, 0, { oculto: true, arte: 'bandido2', corpo: (c => { c.eq.arma2 = null; return c; })(chapeu(null)) })];
const cidadaos = [
  ...LEVA_PRESO,
  cid('tonha', 'Tonha', 'celeste', BAR.x + 30, BAR.y - 62, { alcance: 160, loja: 'tonha', roupa: { camisa: ['#6a2e2a', 1], cabelo: ['#3a2a22', 1] } }),
  cid('anselmo', 'Velho Anselmo', 'andarilho', BAR.x - 150, BAR.y + 70, { roupa: { camisa: ['#7a6a52', 1], cabelo: ['#c8c4bc', 1], camo1: ['#4e4a42', 1], camo2: ['#5a564c', 1], camo3: ['#3e3a34', 1], camo4: ['#48443c', 1] }, corpo: chapeu('chapeu') }),
  cid('vela', 'Irmã Vela', 'zuleica', BAR.x + 95, BAR.y + 100, { roupa: { camisa: ['#5c405e', 1], cabelo: ['#1a1414', 1], camo1: ['#4a3a4c', 1], camo2: ['#56445a', 1], camo3: ['#3a2e3c', 1], camo4: ['#463848', 1] }, corpo: chapeu('lenco') }),
  cid('dimas', 'Dimas, o desertor', 'andarilho', BAR.x - 220, BAR.y + 185, { roupa: { ...ROUPA_FERRUGEM, camisa: ['#6a4a34', 1], cabelo: ['#2a1e16', 1] } }),
  cid('mirela', 'Mirela da caravana', 'zuleica', BAR.x + 275, BAR.y + 175, { roupa: { camisa: ['#3e6a6a', 1], cabelo: ['#5a2e1a', 1] }, corpo: chapeu('chapeu') }),
  cid('kesh', 'Kesh', 'escamado', BAR.x + 200, BAR.y + 60, { roupa: { camisa: ['#4e5a6a', 1], camo1: ['#5a4a3a', 1], camo2: ['#6a5a46', 1], camo3: ['#403428', 1], camo4: ['#4e4234', 1] } }),
  cid('ishka', 'Ishka', 'escamado', BAR.x - 60, BAR.y + 210, { roupa: { camisa: ['#a8743a', 1], pele: ['#8e8a5a', 1], escamas: ['#6a6640', 1] }, corpo: chapeu('turbante') }),
  cid('bento', 'Ferreiro Bento', 'andarilho', BARR[0].x - 10, BARR[0].y - 14, { alcance: 160, loja: 'bento', horario: true, roupa: { camisa: ['#4a3a30', 1], cabelo: ['#141010', 1], camo1: ['#3a3430', 1], camo2: ['#46403a', 1], camo3: ['#2c2824', 1], camo4: ['#38322e', 1] } }),
  cid('lauro', 'Seu Lauro', 'andarilho', BARR[1].x - 10, BARR[1].y - 14, { alcance: 160, loja: 'lauro', horario: true, roupa: { camisa: ['#6a7a4e', 1], cabelo: ['#9a948a', 1] }, corpo: chapeu('chapeu') }),
  cid('iris', 'Dona Íris', 'zuleica', BARR[2].x - 10, BARR[2].y - 14, { alcance: 160, loja: 'iris', horario: true, roupa: { camisa: ['#a63c2c', 1], cabelo: ['#1e1410', 1], camo1: ['#c8b894', 1], camo2: ['#d6c6a2', 1], camo3: ['#a89878', 1], camo4: ['#bcac8a', 1] } }),
  // 31/12/2026: os barbeiros, desenhados com as peças da criação de personagem (pessoal.js)
  ...BARBEIROS, ...MECANICOS, ...GENTE_CENA,
  // v42: a Velha Joana e o Tobias na Vila do Trilho; dois Escamados presos nas jaulas das Correntes (depois vão para a vila)
  cid('joana', 'Velha Joana', 'celeste', LUGAR.vila.x - 100, LUGAR.vila.y - 230, { alcance: 140, loja: 'joana', roupa: { camisa: ['#5a4a6a', 1], cabelo: ['#d8d4cc', 1] }, corpo: chapeu('lenco') }),
  cid('tobias', 'Tobias, o guarda-linha', 'andarilho', LUGAR.vila.x + 230, LUGAR.vila.y + 120, { roupa: { camisa: ['#3e4a5e', 1], cabelo: ['#6a5a4a', 1], camo1: ['#4a4438', 1], camo2: ['#565044', 1], camo3: ['#3a3428', 1], camo4: ['#464034', 1] }, corpo: chapeu('chapeu') }),
  cid('sesh', 'Sesh', 'escamado', 0, 0, { preso: true, roupa: { camisa: ['#6a5a3a', 1], pele: ['#7a8a6a', 1], escamas: ['#5a6a4a', 1] } }),
  cid('varo', 'Varo', 'escamado', 0, 0, { preso: true, roupa: { camisa: ['#5a3a2a', 1], pele: ['#8a7a5a', 1], escamas: ['#6a5a3a', 1] } }),
  // v43: o Cobrador do Dízimo (aparece no portal de três em três dias) e a Lua, atravessadora dos bandidos, no bar
  cid('cobrador', 'O Cobrador do Dízimo', 'andarilho', ...estica(7900 - 190, 3190), { oculto: true, visita: true, roupa: { camisa: ['#e8e2d0', 1], cabelo: ['#2a1e16', 1], camo1: ['#d8ceb4', 1], camo2: ['#e6dcc2', 1], camo3: ['#c4b898', 1], camo4: ['#d2c6a8', 1], mochila: ['#b8902e', 1] }, corpo: chapeu('turbante') }),
  cid('lua', 'Lua, a atravessadora', 'zuleica', BAR.x + 520, BAR.y + 320, { roupa: { camisa: ['#2e2a36', 1], cabelo: ['#0e0a0a', 1], camo1: ['#2a2630', 1], camo2: ['#36303c', 1], camo3: ['#1e1a22', 1], camo4: ['#2a2430', 1] }, corpo: chapeu('lenco') }),
  ...MERCS.map(m => cid(m.id, m.nome, m.folha, m.x, m.y, { mercenario: true, estilo: m.estilo, ela: !!m.ela, preco: m.preco, casa: { x: m.x, y: m.y }, roupa: m.roupa, vidaMax: m.vida || 1.6, equilMax: 1.3, equil: 1.3,
    corpo: (() => { const c = chapeu(m.cab); c.eq.arma1 = novoItem(m.arma); return c; })() })),
  // v53: os Filhos do Sal da Vila das Fendas
  cid('tesh', 'Tesh', 'escamado', 0, 0, { fendas: true, alcance: 160, loja: 'fendas', roupa: { camisa: ['#c8b894', 1], pele: ['#9aa07a', 1], escamas: ['#7a8462', 1] }, corpo: chapeu('oculos') }),
  cid('osha', 'Osha', 'escamado', 36290, 8690, { fendas: true, roupa: { camisa: ['#6a4a7a', 1], pele: ['#b0a88e', 1], escamas: ['#8e8874', 1], camo1: ['#5a4664', 1], camo2: ['#68527a', 1], camo3: ['#483852', 1], camo4: ['#564260', 1] }, corpo: chapeu('lenco') }),
  cid('rukh', 'Rukh, o guia', 'escamado', 35110, 8650, { fendas: true, roupa: { camisa: ['#a63c2c', 1], pele: ['#7a8a6a', 1], escamas: ['#5a6a4e', 1] }, corpo: chapeu('turbante') }),
  cid('sira', 'Sira, do pouso', 'escamado', 0, 0, { fendas: true, roupa: { camisa: ['#2e6a74', 1], pele: ['#a09a6e', 1], escamas: ['#7e7a54', 1] } }),
  cid('nila', 'Filha do Sal', 'escamado', 35560, 8700, { fendas: true, rotina: [[35560, 8700], [35900, 8600], [36000, 8740], [35300, 8620]], prox: 0, espera: 6, roupa: { camisa: ['#c8943c', 1], pele: ['#8e9a72', 1], escamas: ['#6c7a54', 1] } }),
  cid('oru', 'Filho do Sal', 'escamado', 36900, 8640, { fendas: true, rotina: [[36900, 8640], [36600, 8720], [37150, 8600], [36450, 8570]], prox: 0, espera: 12, roupa: { camisa: ['#3a6a8a', 1], pele: ['#8a7e5e', 1], escamas: ['#6a6046', 1] } }),
  ...[estica(7900 - 170, 3380), estica(7900 + 170, 3380)].map(([x, y], i) => cid('guardaPF', 'Guarda do Ponto Final', 'andarilho', x, y, { n: i, roupa: { camisa: ['#3e5a6e', 1], camo1: ['#3a3e40', 1], camo2: ['#464a4c', 1], camo3: ['#2c3032', 1], camo4: ['#383c3e', 1], cabelo: ['#1e1612', 1] }, corpo: (() => { const c = chapeu('capacete'); c.eq.arma1 = novoItem('espada'); return c; })(), guarda: true, vidaMax: 2.4, equilMax: 1.6, equil: 1.6 })),
];
zuleica.arte = 'zuleica'; celeste.arte = 'celeste'; armeiro.arte = 'ruco';
const cidadao = id => cidadaos.find(c => c.id === id);
// v45: lojas e bar por dentro. Quem atende fica atrás do balcão; no bar, a Tonha, a Lua e os mercenários ficam lá dentro,
// e os fregueses de sempre continuam nas mesas de fora.
const CASA = id => CASAS.find(c => c.id === id);
{
  const dentro = (id, casa, dx, dy) => { const [x, y] = CASA(casa).sala, c = cidadao(id); Object.assign(c, { x: x + dx, y: y + dy, sub: true }); if (c.casa) c.casa = { x: c.x, y: c.y }; };
  const meio = casa => CASA(casa).sala[2] / 2;
  dentro('bento', 'armas', meio('armas'), 110); dentro('lauro', 'utilidades', meio('utilidades'), 110); dentro('iris', 'roupas', meio('roupas'), 110);
  dentro('tonha', 'bar', 330, 110); dentro('lua', 'bar', 140, 470);
  dentro('ravi', 'bar', 800, 200); dentro('brita', 'bar', 760, 470); dentro('pequi', 'bar', 520, 520);
  // v58: sentados nas mesas (2 olha para a direita, 6 para a esquerda)
  const senta = (id, x, y, dir) => { const c = cidadao(id); Object.assign(c, { x, y, dir, ang: dir * Math.PI / 4, sentado: dir, banco: { x, y } }); if (c.casa) c.casa = { x, y }; }, [bx, by] = CASA('bar').sala;
  senta('lua', bx + 108, by + 424, 2); senta('ravi', bx + 678, by + 154, 2); senta('brita', bx + 802, by + 434, 6); senta('pequi', bx + 552, by + 474, 6);
  senta('anselmo', BAR.x - 192, BAR.y + 54, 2); senta('ishka', BAR.x - 48, BAR.y + 54, 6); senta('kesh', BAR.x + 132, BAR.y + 74, 6); senta('vela', BAR.x - 322, BAR.y + 154, 2); senta('mirela', BAR.x + 168, BAR.y + 144, 2);
  dentro('tesh', 'fendas', meio('fendas'), 110); dentro('sira', 'pouso', 660, 210);   // v53
}
const LOJA_DA_CASA = { armas: 'bento', utilidades: 'lauro', roupas: 'iris', bar: 'tonha', barP: 'firma', cumbucaV: 'cumbuca', olindaC: 'olinda', poraoB: 'maresia', vidroT: 'vidro' };
function entraCasa(id) {
  const C = CASA(id), n = cidadao(LOJA_DA_CASA[id]);
  if (n && n.oculto) { abreFala(n.nome + ', lá de dentro', ['Tá fechado! Volta de manhã.']); return; }
  const [x, y, w, h] = C.sala;
  $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 120);
  Object.assign(eu, { sub: true, x: C.entra ? C.entra[0] : x + w / 2, y: C.entra ? C.entra[1] : y + h - 30, vx: 0, vy: 0, trava: null, dir: 4, ang: Math.PI }); cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
  som.passo(false, false);
}
function saiCasa(id) {
  const p = CASA(id).porta || (G.base && G.base.b) || LUGAR.poco;   // a casa da base pode ter sido desmontada
  $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 120);
  Object.assign(eu, { sub: false, x: p.x, y: p.y + 30, vx: 0, vy: 0, trava: null, dir: 0, ang: 0 }); cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
}
// onde você está para o mapa: dentro de uma casa conta como a porta dela
const ondeNoMapa = () => { const C = eu.sub && casaEm(eu.x, eu.y); return C && C.porta ? C.porta : eu; };
const noBar = o => Math.hypot(o.x - BAR.x, o.y - BAR.y) < 900 || (o.sub && casaEm(o.x, o.y) === CASA('bar'));
const AC = LUGAR.acampamento;
const COR_CORRENTES = { camisa: ['#3a3a3e', 1], camo1: ['#2e2c2a', 1], camo2: ['#3a3836', 1], camo3: ['#242220', 1], camo4: ['#302e2c', 1], cabelo: ['#141010', 1] };
// o Quadro do Ponto Final: quatro procurados, cada um num canto novo do mapa. A prova sai dos bolsos dele.
const QUADRO = [
  { id: 'caoVelho', nome: 'Cão Velho', arma: 'arco', x: 20600, y: 7250, vida: 1.3, paga: 75, onde: 'atira em quem vai para a Vila do Trilho, nas pedras ao norte da estrada', roupa: { tronco: 'jaqueta', cabeca: 'chapeu' } },
  { id: 'maoTorta', nome: 'Mão-Torta', arma: 'faca', x: 22950, y: 11150, vida: 1.4, paga: 90, onde: 'assalta na trilha entre a vila e o oásis, de faca', roupa: { tronco: 'colete', cabeca: 'lenco', pernas: 'calca' } },
  { id: 'viuva', ela: true, nome: 'Viúva do Sal', arma: 'sabre', x: 27000, y: 10450, vida: 1.6, paga: 115, onde: 'mora nos trilhos antes da Estação Velha, de sabre', roupa: { tronco: 'sobretudo', cabeca: 'turbante', pernas: 'calca' } },
  { id: 'ilario', nome: 'Gordo Ilário', arma: 'maca', x: 15200, y: 14800, vida: 2.0, paga: 140, onde: 'come o que rouba no deserto ao sul do Ponto Final, de maça', roupa: { tronco: 'placas', cabeca: 'capacete', pernas: 'grevas' } },
  { id: 'noCego', nome: 'Nó-Cego', paga: 190, longe: true, onde: 'corta a corda de quem desce na parede dos Cânions; ninguém achou onde dorme' },   // mora na cidade velha (cobre.js)
  ...QUADRO_VIDAS,   // um em cada região viva (vidas.js)
];
const qd = id => ((G.q.quadro || (G.q.quadro = {}))[id] || 0);
const pos = (x, y) => { const [a, b] = estica(x, y); return { x: a, y: b }; };   // posição da planta para o mapa de verdade
const BANDIDOS = [
  { arma: 'espada', x: AC.x - 90, y: AC.y + 110, roupa: { tronco: 'jaqueta' } },
  { arma: 'porrete', x: AC.x + 120, y: AC.y + 130, manha: 0, roupa: { tronco: 'colete' } },
  { arma: 'arco', x: AC.x + 260, y: AC.y - 20, roupa: { pernas: 'calca', cabeca: 'lenco' } },
  { arma: 'maca', x: AC.x + 10, y: AC.y - 10, chefe: true, roupa: { tronco: 'placas', pernas: 'grevas', cabeca: 'capacete' } },
  { arma: 'lanca', ...pos(180, 1950), procurado: true, roupa: { tronco: 'colete', cabeca: 'chapeu', pernas: 'calca' } },
  // v42: os homens das Correntes no salão dos túneis, o Capataz no pátio e dois que ele chama no apito
  ...[[33800, 131250, 'espada'], [34650, 131000, 'porrete'], [34700, 131750, 'lanca'], [33900, 131800, 'arco']].map(([x, y, arma]) => ({ arma, x, y, nome: 'Correntes', grupo: 'correntes', cores: COR_CORRENTES, roupa: { tronco: 'colete', cabeca: 'capuz' } })),
  { arma: 'porrete', x: 34400, y: 134050, nome: 'O Capataz', grupo: 'correntes', chefe: true, boss: 'capataz', cores: { ...COR_CORRENTES, camisa: ['#2a2a2e', 1] }, roupa: { tronco: 'brigantina', pernas: 'grevas', cabeca: 'capacete' } },
  ...[[34250, 133420], [34560, 133420]].map(([x, y]) => ({ arma: 'espada', x, y, nome: 'Correntes', grupo: 'correntes', reforco: true, cores: COR_CORRENTES, roupa: { tronco: 'colete', cabeca: 'capuz' } })),
  // v42: os procurados do Quadro do Ponto Final (vivos ou mortos: basta a prova)
  ...QUADRO.filter(Q => !Q.longe).map(Q => ({ arma: Q.arma, x: Q.x, y: Q.y, nome: Q.nome, cacado: Q.id, vida: Q.vida, roupa: Q.roupa })),
  // v49: Cascos selvagens no Cemitério de Naves. Máquinas sem dono: não fogem, não dormem, não têm fama para perder.
  ...[[16500, 23750, 'porrete'], [17650, 24350, 'maca'], [16950, 25250, 'lanca'], [18100, 25050, 'porrete']].map(([x, y, arma]) => ({ arma, x, y, nome: 'Casco selvagem', grupo: 'cascos', folha: 'casco', vida: 1.8, roupa: {} })),
  // v53: os raspadores das Correntes, no meio do sal (sempre no fim da lista: o save guarda pela ordem)
  ...[[-210, 160, 'porrete'], [250, 100, 'espada'], [60, 240, 'lanca'], [440, 60, 'arco'], [-380, 30, 'porrete']].map(([dx, dy, arma]) => ({ arma, x: LUGAR.raspagem.x + dx, y: LUGAR.raspagem.y + dy, nome: 'Raspador', grupo: 'raspagem', vida: 1.15,
    cores: { ...COR_CORRENTES, camisa: ['#8a8478', 1] }, roupa: { tronco: 'colete', cabeca: 'lenco' } })),
  ...LUTADORES(COR_CORRENTES),   // v54: a escolta das caravanas, os assaltantes de estrada e a patrulha das Correntes
  ...LUTA_DONOS,   // v55: o herdeiro do bando, o piquete e quem volta com a cicatriz
  ...LUTA_ESTRADA,   // v56: o bando do pedágio e o Covil
  ...LUTA_CINZAS,   // v59: os soldados do Forte e a guarda do comboio
  ...LUTA_ARCA,   // v60: a guarda dourada e a escolta do carro da água
  ...LUTA_VERDE,   // v62: a Dona Serra e os quatro dela
  // o resto do bando do Brasa: o vigia, que não dorme e assobia, e mais um
  { arma: 'lanca', x: AC.x - 430, y: AC.y + 40, acamp: 1, vigia: true, nome: 'vigia', roupa: { tronco: 'jaqueta', cabeca: 'capuz', pernas: 'calca' } },
  { arma: 'sabre', x: AC.x + 210, y: AC.y + 200, acamp: 2, vida: 1.1, roupa: { tronco: 'colete', pernas: 'calca' } },
  ...LUTA_VILA,   // 26/12/2026: quem o Cascalho manda para a Vila na Pedra
  ...LUTA_VELHA,   // e o Nó-Cego, na cidade velha (cobre.js)
  ...LUTA_VIDAS,   // as cinco regiões vivas (vidas.js)
  ...LUTA_FAC,   // 29/12/2026: quem os serviços das facções põem no caminho (faccoes.js), sempre no fim
  ...LUTA_SOLO,   // 29/12/2026: os mestres (solo.js)
];
// a manha: o quanto cada um sabe brigar (0 a 3). É do lugar e da pessoa, e nunca muda com o jogador: a estrada tem gente verde, o Forte
// e a Arca têm gente treinada, e continuam assim até o fim. Ela decide a defesa, o ritmo, o contragolpe e o aproveitar de quem se distrai.
const MANHA = { servico: 1, estrada: 0, pedagio: 1, cobranca: 2, raspagem: 1, cascos: 1, escolta: 2, correntes: 2, patrulha: 2, covil: 2, serra: 2, quartel: 3, arca: 3, folheiros: 2, patrulhaV: 3, fiscais: 3, sumido: 3 };
const DEFENDE = [0.24, 0.36, 0.46, 0.54], ROLA = [0.12, 0.16, 0.2, 0.22], RITMO = [1.6, 1.4, 1.05, 0.85], REVIDA = [0.15, 0.35, 0.55, 0.7], AFOITO = [0.6, 1.6, 2.6, 3.4];
const bandidos = BANDIDOS.map((b, i) => {
  const corpo = novoCorpo(); corpo.eq.arma1 = b.chefe || b.grupo === 'cascos' ? novoItem(b.arma) : sorteia(b.arma, 1);
  for (const [s, id] of Object.entries(b.roupa)) corpo.eq[s] = novoItem(id);
  const cap = b.boss === 'capataz';
  return lutador(b.nome || (b.chefe ? 'Brasa' : b.procurado ? 'Dente-de-Ferro' : 'bandido'), b.folha || 'bandido', b.x, b.y, { ...(b.grupo === 'cascos' ? { maquina: true, lento: 0.82 } : {}), inimigo: true, chefe: !!b.chefe, boss: b.boss || (b.chefe ? 'brasa' : null), procurado: !!b.procurado,
    grupo: b.grupo || null, ...(b.caravana !== undefined ? { caravana: b.caravana } : {}), cacado: b.cacado || null, papel: b.papel || null, reforco: !!b.reforco, sub: !!b.dentro || dentroTunel(b.x, b.y), ...(b.cores ? { roupa: b.cores } : {}), casa: { x: b.x, y: b.y }, ia: 'ronda',
    alvo: null, espera: R() * 3, cd: 1, viu: 0, revistado: false, n: i, corpo, equilMax: cap ? 2.9 : b.chefe ? 2.8 : 1, equil: cap ? 2.9 : b.chefe ? 2.8 : 1, vidaMax: cap ? 3.5 : b.chefe ? 2.8 : b.vida || 1, lado: 1,
    acamp: b.acamp || 0, vigia: !!b.vigia, manha: b.manha ?? (b.chefe ? 3 : b.cacado || b.procurado || b.papel === 'herdeiro' || b.papel === 'marcado' ? 2 : MANHA[b.grupo] ?? 1), ladoT: 0, plano: 0,
    ...(b.procurado ? { vidaMax: 1.5, equilMax: 1.6, equil: 1.6 } : {}), ...(b.cacado ? { equilMax: 1.3, equil: 1.3 } : {}), ...(b.grupo === 'cascos' ? { equilMax: 2, equil: 2 } : {}) });
});
// o Sarko: Escamado que puxava sal na fila das Correntes; o Brasa o tomou para vender de volta. Solto, anda com você, luta do seu lado
// e carrega peso. (No código ele é `joca`, o nome de quem ficava na jaula antes: o save guarda assim.)
const ROUPA_JOCA = { camisa: ['#8a4a2e', 1], pele: ['#5c7a86', 1], escamas: ['#3c545f', 1], camo1: ['#5a554c', 1], camo2: ['#6a6458', 1], camo3: ['#46423a', 1], camo4: ['#585248', 1], mochila: ['#5e5040', 1] };
const ROUPA_JOCA2 = { camisa: ['#8a4a2e', 1], cabelo: ['#241812', 1], camo1: ['#5a554c', 1], camo2: ['#6a6458', 1], camo3: ['#46423a', 1], camo4: ['#585248', 1], mochila: ['#5e5040', 1] };
const MOCHILA_JOCA = () => novaGrade(9, 6);   // v47: quem anda com você tem mochila própria
const parceiro = (nome, folha, roupa, resto) => lutador(nome, folha, 0, 0, { amigo: true, roupa, corpo: (() => { const c = novoCorpo(); c.eq.arma1 = null; c.eq.mochila = { ...c.eq.mochila, id: 'mochCouro' }; c.grade = MOCHILA_JOCA(); return c; })(),
  preso: true, modo: 'segue', tatica: 'junto', caidoT: 0, cd: 1, lado: 1, ladoT: 0, usa: 'joca', alcance: 100, ...resto });
// `nosso` é o nome de cada um no código e no save; `camada`, o corpo dele em arte/heroi. `J` (joca.js) entra mais abaixo.
const joca = parceiro('Sarko', 'escamado', ROUPA_JOCA, { nosso: 'joca', camada: 'sarko', canto: 1 });
// 24/12/2026: o Joca, carregador de caravana da Guilda, está na jaula do Covil do pedágio, longe no sul. No código, `joca2`
const joca2 = parceiro('Joca', 'andarilho', ROUPA_JOCA2, { nosso: 'joca2', camada: 'joca', canto: -1 });
const NOSSOS = [joca, joca2], soltos = () => NOSSOS.filter(j => !j.preso && !j.foi);   // foi: não gostou do que viu e foi embora (prosa.js)
const merc = () => (G.merc && cidadaos.find(c => c.id === G.merc.id)) || null;
const CARGAS = [];   // v49: os bichos de carga (preenchida junto com os bichos)
const amigos = () => { const m = merc(); return [...soltos().filter(j => !j.caido), ...(CAO && CAO.dono && !CAO.caido && CAO.modo === 'segue' ? [CAO] : []), ...(m && !m.caido ? [m] : []), ...CARGAS.filter(c => c.dono && !c.caido && !!c.sub === !!eu.sub)]; };
const oNome = o => (o.ela ? 'A ' : 'O ') + o.nome.split(/[ ,]/)[0];
M.jaula2 = M.terras.todas.find(c => c.nome === 'jaula' && Math.hypot(c.x - LUGAR.covil.x - 210, c.y - LUGAR.covil.y - 90) < 6); M.jaula2.alcance = 115;   // a do Covil (terras.js)
function prendeJoca() { prende(joca, M.jaula); prende(joca2, M.jaula2); }
function prende(joca, jaula) {
  Object.assign(joca, { jaula, preso: true, x: jaula.x + 4, y: jaula.y + 2, vx: 0, vy: 0, vida: 1, caido: false, estado: 'livre', acao: null, agachado: true, modo: 'segue', ang: 0, dir: 0, st: {} });
  joca.corpo.eq.arma1 = null; joca.corpo.eq.arma2 = null; joca.corpo.grade = MOCHILA_JOCA(); joca.tatica = 'junto'; joca.estilo = null; joca.J.comeca();
  jaula.img = IMG.jaula; jaula.usa = 'jaula';
}
// v54: a escolta da Guilda só vira inimiga se você atacar a caravana (enquanto isso, luta como guarda)
const protegido = b => b.grupo === 'escolta' && !b.irritado;
const gente = [eu, zuleica, celeste, armeiro, ...guardas, ...cidadaos, ...bandidos, ...NOSSOS];
const porta = { tipo: 'ponto', x: LUGAR.onibus.x + 196, y: LUGAR.onibus.y + 40, usa: 'porta', alcance: 90 };

// ---------- estado ----------
// v54: sete grupos. A fama com os Filhos do Sal é a mesma conta de confiança das Fendas (G.fendas.conf).
function novaRep(r = {}) {
  const o = { ferrugem: 0, moradores: 0, imperio: 0, bandidos: -0.2, guilda: 0, peregrinos: 0, ...r }; delete o.fendas;
  return Object.defineProperty(o, 'fendas', { enumerable: true, get: () => (G.fendas && G.fendas.conf) || 0, set: v => { (G.fendas = G.fendas || {}).conf = v; } });
}
const G = {
  contratos: { oferta: [], aceitos: [] },
  zzz: [], aneis: [], nums: [],
  lendas: {}, colheu: {}, lento: 0, flash: 0, pegadas: [], carcacas: [], kick: { x: 0, y: 0 }, rep: novaRep(), merc: null, casa: null, bau: novaGrade(10, 8), repBandidos: 0, suspeita: false,
  modo: 'inicio', t: 0, min: 7 * 60, dia: 1, amanheceu: 1, fala: null, menu: null, evento: null, parada: 0,
  q: { cantil: 0, ferr: 0, eng: 0, chefe: 0 }, tentEng: 0, esteiraGratis: false, caixaPega: false, conversa: { zuleica: 0, celeste: 0, armeiro: 0, joca: 0 },
  avisou: {}, poeira: [], sangue: [], brilhos: [], areiaVento: [], flechas: [], noChao: [], faiscas: [], visto: new Uint8Array(GW * GH), vistoSub: new Uint8Array(GWS * GHS), espaco: 0, lojas: {},
};
const cam = { x: 0, y: 0 };
camRef = { get x() { return cam.x; }, get w() { return VW; } };
// chão de sal: perto das crostas brancas e na salina (os passos estalam e as pegadas ficam claras)
let SAIS = null;
const noBrancoVivo = o => !o.sub && noBranco(o.x, o.y, 0.97) && !naFenda(o.x, o.y);   // v53: no sal aberto (a fenda é sombra)
const noSal = (x, y) => (noBranco(x, y, 0.95) && !naFenda(x, y)) || (SAIS || (SAIS = M.coisas.filter(c => c.nome === 'sal' || c.nome === 'laje_sal'))).some(s => Math.abs(s.x - x) < 70 && Math.abs(s.y - y) < 38);
const naTela = c => c.x > cam.x - 200 && c.x < cam.x + VW + 200 && c.y > cam.y - 100 && c.y < cam.y + VH + 300;
for (let i = 0; i < 50; i++) G.areiaVento.push({ x: R() * 2000, y: R() * 1200, v: entre(90, 190), c: entre(6, 16) });
const OPC = Object.assign({ calor: true, tremor: true, vibrar: true, fps: false, musica: true, sombras: true, minimapa: true, nitido: true, numeros: true, membros: true, ajuda: true }, (() => { try { const o = JSON.parse(localStorage.getItem('rahal-mvp-opcoes') || '{}'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } })());
if (OPC.nitido === false) { TELA.leve = true; ajusta(); }
if (OPC.troca) { Object.assign(TROCA.t, OPC.troca.t); Object.assign(TROCA.p, OPC.troca.p); }
const guardaOpc = () => { OPC.troca = TROCA; try { localStorage.setItem('rahal-mvp-opcoes', JSON.stringify(OPC)); } catch (e) { /* sem espaço: a opção vale até fechar */ } };
// volume em degraus com nome (sem número na tela); música desligada continua sendo OPC.musica = false, como já era guardado
const NIVEL = [['desligado', 0], ['baixo', 0.3], ['médio', 0.6], ['alto', 1]];
const nivelDe = v => (NIVEL[v] ? v : 3);
const poeVolumes = () => { const s = NIVEL[nivelDe(OPC.volSons)][1]; volumes({ musica: 0.8 * NIVEL[nivelDe(OPC.volMusica) || 3][1], efeitos: s, ambiente: s }); };
poeVolumes();
$('fps').classList.toggle('on', OPC.fps);

// o estoque muda um pouco a cada dia: nem tudo aparece sempre, e o que você levou por último demora uns dias para voltar
const ESGOTA_DIAS = 3;
// a vila que apanha empobrece: menos coisa na prateleira da Jandira e da Nhá Firma
function esvaziaVila() { const p = G.vp ? G.vp.pobre : 0; if (p > 0.15) for (const k of ['jandira', 'firma']) { const g = G.lojas[k].grade, n = Math.ceil(g.l.length * (1 - p * 0.7)); { const t = g.l.length; g.l = g.l.filter((_, i) => (i + G.dia) % t < n); } G.lojas[k].cunhas = Math.round(G.lojas[k].cunhas * (1 - p * 0.6)); } }
function abasteceLojas(cheio = false) {
  G.esgotou = G.esgotou || {};
  for (const [k, l] of Object.entries(LOJAS)) {
    const ids = [...l.vende, ...DON.extra(k), ...CART.para(k)].filter(id => {
      if (!temMapa(id)) return false;   // nada mais a mostrar: ninguém oferece mapa
      if (G.estradas && EST.falta(k, id)) return false;   // v54: a caravana não chegou
      const e = G.esgotou[k + ':' + id];
      if (e != null && e <= G.dia && G.dia - e < (ITENS[id].max ? 1 : ESGOTA_DIAS + (id.length % 3))) return false;   // pilha (comida, flecha) volta no outro dia; peça única demora   // ainda não repôs
      return cheio || sempreTem(k, id) || R() < (ITENS[id].max ? 0.85 : 0.7);   // o de todo dia quase sempre tem; peça única, às vezes
    });
    if (!ids.length && l.vende.length) ids.push(l.vende[0]);
    G.lojas[k] = novaLoja(l.nome, ids, l.especial, l.ilegal, k);
    G.lojas[k].cunhas = DIN.caixa(k, G.lojas[k].cunhas);
  }
  esvaziaVila();
}
function novoJogo(rc = 'humano', cara = null) {
  G.partida = (G.partida || 0) + 1; G.esgotou = {}; G.bencao = G.aguaPere = 0; G.dunas = null; G.donos = null; G.cart = null; G.disse = {}; G.notaT = 0; G.amarelo = 0; G.vesp = 0; G.sinoDia = 0;
  G.lore = { ...LORE_INICIO };
  if (typeof FERAS !== 'undefined') for (const f of FERAS) Object.assign(f, { morto: false, caido: false, oculto: false, come: null, vida: 1, sangra: 0, x: f.casa.x, y: f.casa.y, ia: 'ronda', estado: 'livre', acao: null, st: {}, ...(f === CAO ? { dono: false, confia: 0, modo: 'segue', fome: 0, sede: 0, ferido: 0 } : {}), ...(f.carga ? { dono: false, modo: 'segue', fome: 0, sede: 0, ferido: 0, caidoT: 0, sub: false, grade: novaGrade(f.grade.gw, f.grade.gh) } : {}) });
  eu.raca = RACAS[rc] ? rc : 'humano'; eu.folha = raca().folha; eu.cara = cara ? AP.arruma({ ...cara, raca: eu.raca }) : { ...AP.padrao(eu.raca), antiga: true, gratis: true }; FOTO.k = ''; if (cara) RET.pede(eu.raca);
  for (const f of (M.fogos || []).filter(f => f.feita)) apagaFogueira(f);
  G.monta = null;
  Object.assign(eu, { x: LUGAR.poco.x + 40, y: LUGAR.poco.y + 150, vx: 0, vy: 0, ang: Math.PI, dir: 4, vida: 1, sangra: 0, fol: 1, equil: 1, estado: 'livre', acao: null, caido: false, agachado: false,
    need: { fome: 0.2, sede: 0.15, sono: 0.1 }, corpo: moedasNaMochila(novoPreso()), trava: null, buffer: null });
  Object.assign(G, { queima: 0, min: 7 * 60, dia: 1, amanheceu: 1, q: { cantil: 0, ferr: 0, eng: 0, chefe: 0 }, tentEng: 0, esteiraGratis: false, caixaPega: false,
    conversa: { zuleica: 0, celeste: 0, armeiro: 0, joca: 0 }, rodada: -1, avisou: {}, sangue: [], flechas: [], noChao: [], visto: new Uint8Array(GW * GH), vistoSub: new Uint8Array(GWS * GHS), espaco: 0, lendas: {}, colheu: {}, lento: 0, rep: novaRep(), merc: null, casa: null, bau: novaGrade(10, 8), repBandidos: 0, suspeita: false, presos: 0, proxProcurado: 0, treino: {} });
  MEMB.comeca(null); G.juntos = false; CAR.limpa(); eu.sub = false; for (const j of NOSSOS) j.sub = false; CAO.sub = false;
  G.noChao.push({ id: 'bolsos', q: 1, x: LUGAR.poco.x - 230, y: LUGAR.poco.y + 250, it: novoItem('bolsos'), brilha: true });   // a mochila de quem não chegou ao poço
  for (const c of M.coisas) if (c.usa === 'tamareira') c.colheuDia = -1;
  FER.zera(eu);
  escondePresa();
  for (const v of M.veios) v.carga = MINERIO[v.min].carga;
  for (const c of M.coisas) if (c.usa === 'furto') c.furtadoDia = -1;
  G.contratos = { oferta: [], aceitos: [] }; renovaMural();
  espalhaCalangos();
  for (const m of M.MONTES) m.vazioDia = -1;
  for (const b of bandidos) { b.morreuT = null; b.acordaEm = 0; b.caiuT = 0; b.cativo = b.trocou = false; levanta(b); if (b.vez) { b.vez = 0; poeCara(b); } }
  G.carcacas = []; G.tormenta = null; G.torm = 0; semeiaAchados(); G.cenas = []; G.trilhas = []; trilhasDoDia();
  prendeJoca(); poePresos(); for (const c of cidadaos) if (c.mercenario) dispensa(c, true);
  M.caixaF.oculto = false;
  G.pecasCasco = {}; G.naveVista = {};
  G.mercado = {}; G.fendas = { conf: 0 }; G.ofusca = 0; M.bomba.parada = false;   // v53
  SAB.comeca(); CEN.comeca(); BIO.comeca(); VPE.comeca(); COB.comeca(); VID.comeca(); EST.comeca(); DON.comeca(); EMB.comeca(); CAN.comeca(); TEM.comeca(); DIN.comeca(); CIN.comeca(); ARC.comeca(); VER.comeca(); BAS.comeca(); FOG.arruma(); DUN.comeca(); NOR.comeca(); UTI.comeca(); PRO.comeca(); SEG.comeca(); RIV.comeca(); CAT.comeca(); VAZ.comeca(); COMC.comeca(); FAC.comeca(); SOLO.comeca(); BOL.limpa(); RESP.comeca(); MRC.comeca(); ESC.comeca(); G.lemb = []; DES.comeca(); HAB.comeca(); PES.comeca(); PES.estreia();   // v54 a v67
  if (raca().maquina) { G.rep.imperio = -0.3; G.rep.ferrugem = 0.15; }   // v49: o Império quer as máquinas de volta; a Ferrugem respeita quem é de ferro
  abasteceLojas();
  cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
}
// a Presa da Ossada não fica jogada no chão: o caçador que a levou cravou a lança numa Couraça e não voltou.
// Ela sai da primeira Couraça derrubada. (Saves antigos que ainda a tinham no chão perto da ossada perdem essa cópia.)
function escondePresa() {
  if (!G.lendas.presa) G.noChao = G.noChao.filter(c => !(c.it && c.it.lend === 'presa' && Math.hypot(c.x - LUGAR.ossada.x, c.y - LUGAR.ossada.y) < 400));
}
// os procurados, um de cada vez: quando um vai para a cadeia, dias depois o mural prega o próximo
const PROCURADOS = [
  { nome: 'Dente-de-Ferro', arma: 'lanca', ...pos(180, 1950), roupa: { tronco: 'colete', cabeca: 'chapeu', pernas: 'calca' }, onde: 'rouba caravana nas pedras do oeste, de lança', paga: 65, kg: 96 },
  { nome: 'Zé Faísca', arma: 'sabre', ...pos(4600, 250), roupa: { tronco: 'jaqueta', cabeca: 'lenco', pernas: 'grevas' }, onde: 'assalta quem vai para a pedreira, no canto nordeste, de sabre', paga: 80, kg: 68 },
  { nome: 'Rato do Sal', arma: 'arco', ...pos(1000, 3000), roupa: { tronco: 'colete', cabeca: 'lenco', pernas: 'calca' }, onde: 'atira em quem corta sal, perto da salina, de arco', paga: 95, kg: 57 },
];
const procAtual = () => PROCURADOS[G.presos] || null;
const CARA_DE = { 'Cobra-Estrada': 'cobra_estrada', Cascalho: 'cascalho', Brasa: 'brasa', 'O Capataz': 'capataz', 'Dente-de-Ferro': 'dente', 'Zé Faísca': 'ze_faisca', 'Rato do Sal': 'rato', 'Cão Velho': 'cao_velho', 'Mão-Torta': 'mao_torta', 'Viúva do Sal': 'viuva', 'Gordo Ilário': 'ilario',
  'Escolta da Guilda': 'escolta', Raspador: 'raspador', 'Casco selvagem': 'selvagem', 'O Riscado': 'riscado', 'Tição': 'ticao', Fagulha: 'fagulha', Borralho: 'borralho', Cinza: 'cinza', 'Carvão': 'carvao', 'Tenente Cravo': 'cravo', 'Soldado do Forte': 'soldado', 'Patrulha do Forte': 'guarda_ferrugem', 'Capitã Áurea': 'aurea', 'Guarda Dourado': 'dourado', 'Dona Serra': 'serra', Folheiro: 'folheiro', Sangrador: 'sangrador', 'O Desmanchador': 'rebite', 'Fiscal da Arca': 'dourado', 'O Craca': 'craca', 'O Falso Guia': 'falso', Corisca: 'corisca', Machadeiro: 'serrador_a', Toreiro: 'serrador_b' };
function caraDe(b) { b.arte = CARA_DE[b.nome] || ((b.grupo === 'mestre' || b.grupo === 'roda') && b.papel) || b.arte0; }   // o nome muda quando o procurado ou o herdeiro é outro
function vestePronto(b) {   // veste o procurado da vez e põe no lugar dele
  const P = procAtual(); if (!P) return; b.kg = P.kg;
  b.nome = P.nome; b.casa = { x: P.x, y: P.y };
  for (const k of ['tronco', 'cabeca', 'pernas', 'pes']) b.corpo.eq[k] = P.roupa[k] ? novoItem(P.roupa[k]) : null;
  BANDIDOS[b.n].arma = P.arma;
}
function some(b) { deixaCorpo(b); Object.assign(b, { caido: true, oculto: true, revistado: true, carregado: false, ia: 'caido' }); }
// quem vem no lugar de quem morreu: cara nova (só quem não tem nome próprio), e o corpo do outro arrastado para fora do posto
const CARAS_DE = { Correntes: ['corrente_a', 'corrente_b'], bandido: ['bandido1', 'bandido2', 'bandido3'] };
function poeCara(b) { const l = CARAS_DE[b.nome === 'Correntes' ? 'Correntes' : 'bandido']; b.arte0 = l[(b.n + (b.vez || 0)) % l.length]; caraDe(b); }
const fogoDe = b => b.grupo === 'correntes' ? M.fogoTunel : b.grupo === 'raspagem' ? M.fogoRaspagem : M.fogueira;
const lugarFogoDe = b => { const f = fogoDe(b); return b.acamp ? { x: f.x + [0, 130][b.acamp - 1], y: f.y + [0, 90][b.acamp - 1] } : b.n >= 4 ? b.casa : { x: f.x + [-70, 70, 0, -20][b.n], y: f.y + [30, 30, 70, -40][b.n] }; };
const postosDe = b => [b.casa, lugarFogoDe(b)];
function arrastaCorpos() {
  if (!G.carcacas || !G.carcacas.length) return;
  const todos = bandidos.filter(b => !b.caido && !b.oculto), P = 110;
  for (const c of G.carcacas) {
    if (c.fera) continue;
    const ps = todos.filter(b => !!b.sub === !!c.sub).flatMap(postosDe), perto = (x, y) => ps.some(q => Math.hypot(q.x - x, q.y - y) < P);
    if (!perto(c.x, c.y)) continue;
    procura: for (let r = 150; r <= 600; r += 50) for (let k = 0; k < 12; k++) {
      const a = (k + (c.x + c.y) % 12) * Math.PI / 6, x = c.x + Math.cos(a) * r, y = c.y + Math.sin(a) * r * 0.7;
      if (perto(x, y) || dentroTunel(x, y) !== !!c.sub || G.carcacas.some(o => o !== c && !!o.sub === !!c.sub && Math.hypot(o.x - x, o.y - y) < 60)) continue;
      const p = { x, y, raio: 16, vx: 0, vy: 0, sub: !!c.sub }; empurra(p, M.coisas, []); if (Math.hypot(p.x - x, p.y - y) > 4) continue;
      c.x = Math.round(x); c.y = Math.round(y); break procura;
    }
  }
}
function levanta(b) {
  if (b.cativo || b.caido && !b.oculto && b.acordaEm > G.dia * 1440 + G.min && dist(b, eu) < 1200) return;   // v72: está preso, ou apagado ali do seu lado
  b.apagado = b.amarrado = 0; b.ferida = null; b.tala = false;
  if (EMB.tira(b) || CIN.tira(b) || ARC.tira(b) || VER.tira(b) || VPE.tira(b) || VID.tira(b) || b.grupo === 'mestre' || b.grupo === 'roda') return;   // v56: quem cobra na estrada volta pela conta do dia (emboscada.js)
  deixaCorpo(b);   // v46: quem não levantou fica no chão
  if (b.cacado && qd(b.cacado) >= 2 || b.grupo === 'correntes' && b.boss && G.q.capataz || DON.fica(b) || LEND_DE[b.cacado] && G.lendas[LEND_DE[b.cacado]] || b.reforco || b.grupo === 'escolta' || b.grupo === 'estrada' || b.grupo === 'servico' || b.grupo === 'raspagem' && G.fendas && G.fendas.canta) { if (DON.fica(b)) DON.sai(b); else some(b); return; }   // procurado já pago, túneis limpos, reforço que ainda não foi chamado
  if (b.procurado && (!procAtual() || G.dia < G.proxProcurado)) { Object.assign(b, { caido: true, oculto: true, revistado: true, carregado: false }); return; }   // na cadeia, ou o próximo ainda não chegou
  if (b.procurado) vestePronto(b);
  else if (b.caido && b.trocou && !b.chefe && !b.cacado && !b.papel) { b.vez = (b.vez || 0) + 1; poeCara(b); }
  Object.assign(b, { irritado: false, x: b.casa.x, y: b.casa.y, vx: 0, vy: 0, vida: 1, sangra: 0, fol: 1, equil: b.equilMax, caido: false, revistado: false, ia: 'ronda', estado: 'livre', acao: null, viu: 0,
    st: {}, furia: false, apresentou: false, carregado: false, oculto: false, acorda: 0, acordaEm: 0, trocou: false });
  b.corpo.eq.arma1 = b.chefe || b.grupo === 'cascos' ? novoItem(BANDIDOS[b.n].arma) : sorteia(BANDIDOS[b.n].arma, 1);
}

function aviso(txt, dur = 3.2) {
  txt = completa(txt); dur = Math.max(dur, Math.min(15, 1.1 + txt.length / 19));   // frase comprida fica o tempo de ler
  aviso.ate = performance.now() + dur * 1000;
  $('aviso').textContent = txt; $('aviso').classList.add('on');
  clearTimeout(aviso.t); aviso.t = setTimeout(() => $('aviso').classList.remove('on'), dur * 1000);
}
const hora = () => G.min / 60;
const ehNoite = () => hora() >= 20 || hora() < 5.5;
function escuridao() {   // onde você está agora; lá fora é escuridaoFora
  if (eu.sub && NOR.dentro()) return NOR.escuro();   // v65
  if (eu.sub && VID.grande()) return VID.escuro() * (VID.coruja() ? 0.45 : 1);   // os lugares grandes das regiões vivas
  if (eu.sub && COB.dentro()) return COB.escuro();   // a mina de cobre e a cidade velha
  if (eu.sub) return casaEm(eu.x, eu.y) ? (casaEm(eu.x, eu.y).id === 'gruta' ? 0.66 : casaEm(eu.x, eu.y).branca ? 0.16 : 0.42) : 0.8;   // nos túneis é sempre noite; dentro de casa, a luz dos lampiões
  return escuridaoFora() * (VID.coruja() ? 0.45 : 1);
}
function escuridaoFora() {
  const h = hora();
  if (h >= 7 && h < 18) return 0;
  if (h >= 18 && h < 21) return (h - 18) / 3;
  if (h >= 21 || h < 4) return 1;
  return 1 - (h - 4) / 3;
}
function vibra(forca, ms) {
  if (!OPC.vibrar) return;
  for (const p of navigator.getGamepads ? navigator.getGamepads() : []) {
    const v = p && p.vibrationActuator;
    if (v && v.playEffect) v.playEffect('dual-rumble', { duration: ms, strongMagnitude: forca, weakMagnitude: forca * 0.6 }).catch(() => {});
  }
}

// ---------- golpes de cada classe de arma ----------
// q: quadros da folha; p: onde muda de quadro; dur: segundos (dividido pela velocidade da arma);
// ativo: parte do golpe em que ele acerta; passo: quanto o corpo avança; mul: força; fol: fôlego gasto (vezes o da arma)
const GOLPES = {
  lamina: {
    leve: [
      { q: ['golpe1', 'golpe2', 'golpe3', 'golpe4'], p: [0.3, 0.5, 0.7], dur: 0.4, ativo: [0.3, 0.56], passo: 120, mul: 1 },
      { q: ['corteb1', 'corteb2', 'corteb3'], p: [0.3, 0.62], dur: 0.38, ativo: [0.28, 0.56], passo: 110, mul: 1.05 },
      { q: ['golpe1', 'golpe2', 'golpe3', 'golpe4'], p: [0.3, 0.5, 0.7], dur: 0.44, ativo: [0.3, 0.56], passo: 150, mul: 1.25 },
    ],
    forte: { q: ['forte1', 'forte2', 'forte3'], p: [0.48, 0.66], dur: 0.74, ativo: [0.48, 0.66], passo: 170, mul: 2, fol: 2 },
    corrida: { q: ['forte1', 'forte2', 'forte3'], p: [0.3, 0.55], dur: 0.6, ativo: [0.3, 0.56], passo: 340, mul: 1.6, fol: 1.6 },
  },
  // facas gêmeas: um golpe, dois cortes, sempre no mesmo alvo (dois: em que parte do golpe sai o segundo)
  gemeas: {
    leve: [
      { q: ['golpe1', 'golpe2', 'golpe3', 'corteb1', 'corteb2', 'corteb3'], p: [0.2, 0.32, 0.46, 0.58, 0.72], dur: 0.56, ativo: [0.2, 0.42], dois: 0.6, passo: 110, mul: 1 },
      { q: ['corteb1', 'corteb2', 'corteb3', 'golpe1', 'golpe2', 'golpe3'], p: [0.2, 0.32, 0.46, 0.58, 0.72], dur: 0.56, ativo: [0.2, 0.42], dois: 0.6, passo: 120, mul: 1.1 },
    ],
    forte: { q: ['forte1', 'forte2', 'forte3'], p: [0.48, 0.66], dur: 0.7, ativo: [0.48, 0.66], passo: 190, mul: 2.4, fol: 2 },
    corrida: { q: ['forte1', 'forte2', 'forte3'], p: [0.3, 0.55], dur: 0.58, ativo: [0.3, 0.56], passo: 360, mul: 2, fol: 1.6 },
  },
  lanca: {
    leve: [
      { q: ['estoca1', 'estoca2', 'estoca3'], p: [0.34, 0.62], dur: 0.46, ativo: [0.34, 0.6], passo: 140, mul: 1 },
      { q: ['estoca1', 'estoca2', 'estoca3'], p: [0.3, 0.62], dur: 0.44, ativo: [0.3, 0.6], passo: 160, mul: 1.1 },
    ],
    forte: { q: ['estoca1', 'estoca2', 'estoca3'], p: [0.55, 0.75], dur: 0.82, ativo: [0.55, 0.74], passo: 240, mul: 2, fol: 2, alc: 1.2 },
    corrida: { q: ['estoca1', 'estoca2', 'estoca3'], p: [0.3, 0.6], dur: 0.6, ativo: [0.3, 0.6], passo: 380, mul: 1.7, fol: 1.6, alc: 1.15 },
  },
  clava: {
    leve: [
      { q: ['pancada1', 'pancada2', 'pancada3'], p: [0.42, 0.64], dur: 0.62, ativo: [0.42, 0.62], passo: 90, mul: 1 },
      { q: ['pancada1', 'pancada2', 'pancada3'], p: [0.4, 0.64], dur: 0.62, ativo: [0.4, 0.62], passo: 100, mul: 1.15 },
    ],
    forte: { q: ['pancada1', 'pancada2', 'pancada3'], p: [0.6, 0.78], dur: 0.98, ativo: [0.6, 0.78], passo: 120, mul: 2.2, fol: 2.2 },
    corrida: { q: ['pancada1', 'pancada2', 'pancada3'], p: [0.38, 0.62], dur: 0.72, ativo: [0.38, 0.62], passo: 300, mul: 1.8, fol: 1.8 },
  },
};
const armaDe = f => (MEMB ? MEMB.arma(f, arma(f.corpo)) : arma(f.corpo));
// v67: o golpe a mais, que o corpo aprende com o uso
GOLPES.lamina.mais = [...GOLPES.lamina.leve, { q: ['corteb1', 'corteb2', 'corteb3'], p: [0.3, 0.62], dur: 0.46, ativo: [0.3, 0.58], passo: 190, mul: 1.5 }];
GOLPES.gemeas.mais = [...GOLPES.gemeas.leve, { ...GOLPES.gemeas.leve[0], passo: 160, mul: 1.3 }];
GOLPES.lanca.mais = [...GOLPES.lanca.leve, { q: ['estoca1', 'estoca2', 'estoca3'], p: [0.32, 0.62], dur: 0.52, ativo: [0.32, 0.6], passo: 220, mul: 1.4, alc: 1.1 }];
GOLPES.clava.mais = [...GOLPES.clava.leve, { q: ['pancada1', 'pancada2', 'pancada3'], p: [0.44, 0.66], dur: 0.7, ativo: [0.44, 0.64], passo: 130, mul: 1.45 }];
const levesDe = f => { const ar = armaDe(f), set = golpesDe(ar); return f === eu && set.mais && sabe(ar.classe, 1) ? set.mais : set.leve; };
const golpesDe = ar => GOLPES[ar.gesto || ar.classe] || GOLPES.lamina;
const pesoDe = ar => clamp((ar.kg || 0.6) / 3.4, 0.15, 1);
// o golpe deixa um rastro no ar: o caminho da ponta da arma durante a parte que acerta
function rastro(f, a, k0, k1) {
  if (!naTela(f)) return;
  const ar = armaDe(f), alc = ar.alc * (a.g.alc || 1), q = a.g.q[0];
  const k = clamp((k0 - a.g.ativo[0]) / (a.g.ativo[1] - a.g.ativo[0]), 0, 1);
  let off = 0, h = 95, r = alc * 0.72;
  if (q.startsWith('golpe')) off = 1.1 - k * 2.2;            // corte da direita para a esquerda
  else if (q.startsWith('corteb')) off = -1.1 + k * 2.2;     // e de volta
  else if (q.startsWith('forte') || q.startsWith('pancada')) { h = 175 - k * 120; r = alc * (0.45 + k * 0.4); }   // por cima, descendo
  else if (q.startsWith('estoca')) { r = 30 + k * alc * 0.85; h = 90; }   // estocada: a ponta vai reto
  const an = f.ang + off;
  a.rastro = a.rastro || [];
  a.rastro.push({ x: f.x + Math.sin(an) * r, y: f.y - h + Math.cos(an) * r * 0.62, t: 0 });
}
function comecaGolpe(f, tipo, n = 0) {
  const a = armaDe(f);
  if (f.caido || f.estado === 'atordoado' || f.estado === 'dano') return false;
  if (a.classe === 'arco' || a.tiro === 'arpao' && tipo === 'forte' && f === eu) return comecaArco(f);
  if (f.fol <= 0.02) { if (f === eu) aviso('Sem fôlego.', 1); return false; }
  const set = golpesDe(a), g0 = tipo === 'forte' ? set.forte : tipo === 'corrida' ? set.corrida : levesDe(f)[n % levesDe(f).length];
  f.fol -= a.fol * (g0.fol || 1) * (f === eu && BIO.tem('breu') ? 0.7 : 1); f.folPausa = 0.7;
  f.estado = 'golpe'; f.bloqueando = false;
  f.acao = { g: g0, tipo, n, t: 0, dur: g0.dur / a.vel / (f.furia ? 1.22 : 1) * MEMB.ritmo(f, tipo) + (f === eu ? UTI.saque() : 0), bateu: new Set(), carga: 0, segura: tipo === 'forte' };
  if (f === eu) { if (!f.trava) IMS.golpeNoAr(); if (eu.agachado) eu.furtivo = 0.6; eu.agachado = false; }   // golpe saindo do agachado: ainda não te notaram
  const o = f.trava || f.alvoLuta;
  if (o) { f.ang = angDe(o.x - f.x, o.y - f.y); f.dir = dirDe(f.ang); }
  if (f.inimigo && naTela(f)) G.brilhos.push({ x: f.x + Math.sin(f.ang) * 18, y: f.y - 150, t: 0, v: 0.45, aviso: tipo !== 'leve', arma: 1 });
  return true;
}
function comecaArco(f) {
  if (f === eu && !UTI.podeAtirar(armaDe(eu))) return false;
  if (f?.nosso && flechasNa(f.corpo.grade) <= 0) return false;
  const ar = armaDe(f), it = f.corpo.eq.arma1;
  if (ar.arma && it.solta) {   // besta sem corda armada: joelho no chão até ela travar
    f.estado = 'arma'; f.bloqueando = false; f.acao = { t: 0, dur: ar.arma * (f === eu && sabe('arco', 2) ? 0.75 : 1) }; if (naTela(f)) som.em(f.x).bloqueio(0.1); return true;
  }
  if (f.inimigo && ar.id !== 'arco' && naTela(f)) G.brilhos.push({ x: f.x + Math.sin(f.ang) * 18, y: f.y - 150, t: 0, v: 0.6, aviso: true, arma: 1 });   // vem tiro forte: dá para ver antes
  f.estado = 'puxa'; f.bloqueando = false; f.acao = { t: 0, puxa: 0 };
  return true;
}
function soltaFlecha(f) {
  const p = f.acao.puxa;
  f.estado = 'solta'; f.acao = { t: 0 };
  if (f === eu && armaDe(eu).tiro) return UTI.atira(armaDe(eu), p);   // v66: pedra, dardo, boleadeira ou arpão
  const ar = armaDe(f), it = f.corpo.eq.arma1;
  if (p < 0.22 && !ar.cheia) return;   // não puxou o bastante: a flecha cai
  const p1 = ar.cheia ? 1 : p, mun = f === eu ? UTI.flecha() : f?.nosso ? UTI.flechaDa(f.corpo.grade) : 'flecha', M1 = FLECHAS[mun], molha = M1.queima && !f.sub && VER.chove() > 0.2;
  if (f === eu || f?.nosso) tira(f.corpo.grade, mun, 1);
  if (ar.arma) { it.solta = true; f.acao.dur = 0.35; }
  // na sua mão a corda cheia rende o triplo de um tiro afobado; os outros atiram sempre do mesmo jeito
  const forca = f === eu ? (0.35 + 0.95 * p1 * p1) : (0.5 + p1 * 0.8) * 0.77;
  let a = f.ang;
  const o = f.trava || f.alvoLuta || f === eu && alvoNoRumo(), v = ar.voa[0] + p1 * ar.voa[1];
  if (o) { const t = dist(f, o) / v; a = angDe(o.x + o.vx * t - f.x, o.y + o.vy * t - f.y); }
  G.flechas.push({ x: f.x + Math.sin(a) * 30, y: f.y + Math.cos(a) * 30 / 1.6, vx: Math.sin(a) * v, vy: Math.cos(a) * v / 1.6, dono: f, dano: ar.dano * forca * M1.mul, ef: ar.ef || (molha ? null : M1.ef) || (p1 >= 0.98 && f === eu ? ar.efCheia : null), ar: f === eu || f.nosso ? ar : null, x0: f.x, y0: f.y, calmo: !!o && o.ia !== 'luta', mun, fogo: M1.queima && !molha, fura: (ar.fura || 1) * (M1.fura || 1), rompe: ar.rompe, eq: p1 >= 0.98 && f === eu ? Math.max(ar.eq, 0.12) * 1.9 : 0.15, vida: ar.voa[2] * (f === eu && sabe('arco', 3) ? 1.45 : 1) });
  som.em(f.x).vento_golpe(ar.arma ? 0.7 : 0.2 + (f === eu && p1 > 0.98 ? 0.15 : 0));
}
// quadro da folha de cada um
function quadroDe(p) {
  if (p.caido || p.apagado) return 'caido';
  { const q = CAT.quadro(p); if (q) return q; }   // de mãos presas, ou dentro da gaiola
  { const q = MEMB.quadro(p); if (q) return q; }   // se arrastando, de muleta ou nas costas de alguém
  if (p === eu && (eu.carrega || eu.estado === 'ergue')) { const q = CAR.quadro(); if (q) return q; }
  if (p.gesto) { const q = CEN.quadro(p); if (q) return q; }
  if (p === eu && CAV.gesto() && !['dano', 'atordoado'].includes(p.estado)) { const q = CAV.quadro(); if (q) return q; }
  const a = p.acao;
  if (p.estado === 'dano' || p.estado === 'atordoado') return 'dano';
  if (p.estado === 'golpe' && a) {
    const k = a.t / a.dur, q = a.g.q, lim = a.g.p;
    let i = 0; while (i < lim.length && k >= lim[i]) i++;
    return q[Math.min(i, q.length - 1)];
  }
  if (p.fera) return quadroFera(p);
  if (p.estado === 'puxa') return p === eu && UTI.gestoTiro(0) || 'arco1';
  if (p.estado === 'arma') return 'agachado';
  if (p.estado === 'solta') return p === eu && UTI.gestoTiro(1) || 'arco2';
  if (p.estado === 'rola' && a) return 'rola' + (1 + Math.min(3, Math.floor(a.t / a.dur * 4)));
  if (p.estado === 'olha') return 'parado';
  if (['cata', 'enfaixa', 'abre', 'furta', 'assa', 'bebe', 'come', 'faz'].includes(p.estado) && !(p.estado === 'enfaixa' && p.anda)) return 'agachado';
  if (p.preso || p.dorme) return 'agachado';
  if (p.estado === 'minera' && a) { const k = (a.t % 0.75) / 0.75; return k < 0.5 ? 'pancada1' : k < 0.68 ? 'pancada2' : 'pancada3'; }
  if (p.bloqueando) return 'bloqueio';
  if (p.agachado) return 'agachado';
  if (p.ferida) { const q = FER.quadro(p); if (q) return q; }   // o corpo mostra onde dói
  if (p.anda) return (p.correndo ? 'corre' : 'passo') + (1 + Math.floor(p.ph) % 8);
  return 'parado';
}
// o golpe acerta? (chamado em cada quadro da parte ativa)
// Um golpe acerta UM só: o primeiro que a lâmina encontra. Entre os que estão no alcance e na frente, vale o travado
// (ou o alvo da briga); senão, o mais na direção do golpe e mais perto. Quem está atrás dele fica protegido.
function acerta(at) {
  const a = at.acao;
  if (a.bateu.size) return;   // já acertou alguém: o golpe para nele
  const ar = armaDe(at), alc = ar.alc * (a.g.alc || 1);
  const alvos = at.arena ? [at.arena] : at.inimigo ? [eu, ...amigos(), ...guardasNaLuta()] : [...bandidos.filter(b => (at === eu || !protegido(b)) && !(b.arena && b.arena !== at)), ...ferasBravas()];
  const fx = Math.sin(at.ang), fy = Math.cos(at.ang), pref = at.trava || at.alvoLuta;
  let m = null, mNota = 1e9, mux = 0, muy = 0;
  for (const o of alvos) {
    if (o === at || o.caido || o.oculto || o.carregado) continue;
    const dx = o.x - at.x, dy = (o.y - at.y) * 1.6, d = Math.hypot(dx, dy);
    if (d > alc + 22 || d < 0.01) continue;
    const frente = (dx * fx + dy * fy) / d;
    if (frente < ar.arco) continue;
    const nota = d * (2.2 - frente) * (o === pref ? 0.45 : 1);
    if (nota < mNota) { mNota = nota; m = o; mux = dx / d; muy = dy / d; }
  }
  if (m) {
    a.bateu.add(m);
    let mul = 1;
    if (at === eu) { gastaFio(eu.corpo.eq.arma1); UTI.golpeou(m, ar); mul = treinoMulDano(ar.classe) * (raca().maquina ? (G.pecasCasco && G.pecasCasco.braco ? 1.25 : 1.1) : 1); if (m.inimigo) { const q = HAB.aula(m); treina(ar.classe, 0.05 * q); if (ar.classe === 'clava') treina('forca', 0.03 * q); } }
    a.alvo = m; a.forca = ar.dano * mul * a.g.mul;   // o segundo corte das facas gêmeas vai no mesmo
    recebe(m, at, ar.dano * mul * a.g.mul * (1 + a.carga * 0.7), a.tipo === 'forte' || a.tipo === 'corrida', ar, mux, muy); return; }
  if (at === eu || at?.nosso) for (const c of CALANGOS) {   // ninguém na frente: pode ser um calango
    if (!c.vivo) continue;
    const dx = c.x - at.x, dy = (c.y - at.y) * 1.6, d = Math.hypot(dx, dy);
    if (d < alc + 10 && d > 0.01 && (dx * fx + dy * fy) / d > ar.arco) { a.bateu.add(c); matouCalango(c, dx / d, dy / d); return; }
  }
}
// o outro corte das facas gêmeas: só em quem o primeiro acertou, se ainda estiver ao alcance
function segundoCorte(at, a) {
  const o = a.alvo, ar = armaDe(at); if (!o || o.caido || o.oculto) return;
  const dx = o.x - at.x, dy = (o.y - at.y) * 1.6, d = Math.hypot(dx, dy) || 1; if (d > ar.alc + 50) return;
  recebe(o, at, a.forca, false, ar, dx / d, dy / d);
}
// alguém leva um golpe (ou uma flecha)
function recebe(o, at, dano, forte, ar, ux, uy, flecha = false) {
  if (o.arena && at && at !== o.arena || at && at.arena && o !== at.arena) return;   // num duelo ninguém se mete (solo.js)
  if (o === eu && eu.susto > 0 && at && at.inimigo) return;   // dois golpes no mesmo instante: conta o primeiro, e dá tempo de reagir
  if (o.ifr > 0) { if (o === eu && at && at.inimigo) treina('esquiva', 0.1); return; }
  if (at !== eu && !at.inimigo) { dano *= HAB.danoDele(at); if (o.inimigo) HAB.ensina(at, 'luta', 0.05 * HAB.aula(o)); }   // v67: quem anda com você também aprende
  if (!o.inimigo && o !== eu && at && at.inimigo && COM.foge()) { dano *= 0.45; forte = false; }   // recuando com você: o golpe pega de raspão e não derruba
  dano *= FER.golpe(at) * MEMB.dano(at);   // quem bate com o braço ruim bate mais fraco
  const lancaCorrida = at === eu && ar.classe === 'lanca' && !flecha && eu.acao && eu.acao.tipo === 'corrida' && sabe('lanca', 3);
  if (o !== eu && !o.inimigo) HAB.ensina(o, 'defesa', 0.06);   // rolando: o golpe passa
  const dirAt = angDe(at.x - o.x, at.y - o.y), deFrente = Math.abs(difAng(o.ang, dirAt)) < 1.3;
  const escudo = (o === eu || o?.nosso) && escudoNoBraco(o.corpo);
  if (o.bloqueando && deFrente && !ar.passa && !lancaCorrida) {
    if (escudo && flecha) { som.em(o.x).bloqueio(0.3); faisca(o.x - ux * 16, o.y - 95, '#ffe8a0', 6); if (o === eu) treina('bloqueio', 0.05); return; }   // no escudo, flecha não passa
    if (o !== eu && !flecha && HAB.sabeDele(o, 'defesa', 2) && R() < 0.35) { at.estado = 'atordoado'; at.acao = { t: 0, dur: 1.1 }; at.aberto = 1.1; at.bloqueando = false; som.em(o.x).bloqueio(0.6); faisca(o.x - ux * 20, o.y - 90, '#fff6c0', 14); return; }
    if (o === eu && o.blVale !== false && o.blT < 0.18 + tk('bloqueio') * 0.002 && flecha && sabe('bloqueio', 3)) { treina('bloqueio', 0.12); som.aparo(); faisca(o.x - ux * 20, o.y - 95, '#fff6c0', 14); return; }
    if (o === eu && o.blVale !== false && o.blT < 0.18 + tk('bloqueio') * 0.002 && !flecha) {   // aparo: bloqueio no tempo certo (a janela cresce com o Bloqueio)
      treina('bloqueio', 0.12 * HAB.aula(at));
      o.blFim = -9; const ab = (sabe('bloqueio', 3) ? 1.9 : 1.3) * (at.chefe ? 0.62 : 1);   // chefe se recompõe antes
      at.estado = 'atordoado'; at.acao = { t: 0, dur: ab }; at.aberto = ab; at.bloqueando = false;
      if (sabe('bloqueio', 2)) for (const x of [...bandidos, ...ferasBravas()]) if (x !== at && !x.caido && !x.oculto && x.inimigo && !x.chefe && !(x.fera && FERA[x.fera].grande) && dist(x, eu) < 170) { const d = dist(x, eu) || 1; x.vx += (x.x - eu.x) / d * 420; x.vy += (x.y - eu.y) / d * 260; if (x.estado !== 'atordoado') { x.estado = 'dano'; x.acao = { t: 0, dur: 0.45 }; x.bloqueando = false; } }
      som.aparo(); G.parada = 0.12; G.tremor = 0.2; vibra(0.6, 150); anel(o.x - ux * 20, o.y - 95, '#fff6c0', 70, 0.4);
      faisca(o.x + ux * -20, o.y - 90, '#fff6c0', 18);
      if (!G.avisou.aparo) { G.avisou.aparo = 1; aviso('Aparou! Golpeie agora para um contragolpe.', 3); }
      return;
    }
    const custo = dano * (ar.classe === 'clava' ? 4 : 2.6) * (forte ? 1.4 : 1) * (o === eu ? 1 - tk('bloqueio') * 0.012 : 1) * (escudo ? 0.45 : 1) * (flecha && o === eu && sabe('bloqueio', 1) ? 0.2 : 1) * (at === eu && ar.classe === 'clava' && sabe('clava', 2) ? 1.7 : 1) * (ar.rompe || 1) * FER.guarda(o) * MEMB.guarda(o);
    if (o === eu) treina('bloqueio', 0.06 * HAB.aula(at));
    o.fol -= custo; o.folPausa = 0.9;
    som.em(o.x).bloqueio(pesoDe(ar)); faisca(o.x - ux * 16, o.y - 95, '#ffe8a0', 8 + pesoDe(ar) * 8); G.parada = Math.max(G.parada, 0.05 + pesoDe(ar) * 0.04);
    o.vx += ux * 60 * (0.5 + pesoDe(ar)); o.vy += uy * 40 * (0.5 + pesoDe(ar));
    if (o === eu || at === eu) chuta(ux * 2, uy * 1.4);
    if (o.fol < 0) { o.fol = 0; o.estado = 'atordoado'; o.bloqueando = false; o.acao = { t: 0, dur: 1.0 }; o.aberto = 1; som.quebra(); if (o === eu) aviso('A guarda quebrou!', 1.5); }
    else if (ar.classe === 'clava' && !flecha) o.vida -= dano * 0.12;
    if (o.inimigo && o.manha !== undefined && !flecha && o.estado === 'livre' && R() < REVIDA[o.manha]) { o.cd = 0; o.blTempo = Math.min(o.blTempo || 0, 0.12); }   // defendeu e já devolve
    if (!flecha && at.estado === 'golpe' && !forte) { at.vx -= ux * 140; at.vy -= uy * 140 / 1.6; }   // o golpe bate e volta
    return;
  }
  // golpe pelas costas em quem não te viu (agachado chega sem ser notado)
  const pelasCostas = at === eu && o.inimigo && !flecha && o.ia !== 'luta' && (o.dorme || Math.abs(difAng(o.ang, angDe(at.x - o.x, at.y - o.y))) > 1.9);
  const critico = (o.aberto > 0 || pelasCostas) && !flecha;
  if (critico) { dano *= o.chefe ? 2.1 : 3; o.aberto = 0; anel(o.x, o.y - 95, '#ff7a4a', 80, 0.45); if (at === eu || o === eu) { G.lento = Math.max(G.lento, 0.28); G.flash = Math.max(G.flash, 0.18); } }
  if (pelasCostas) treina('furtivo', 0.15);
  if (pelasCostas && !G.avisou.costas) { G.avisou.costas = 1; aviso('Pelas costas! Quem não te vê leva o golpe inteiro.', 3); }
  const parte = R() < 0.15 ? 'cabeca' : R() < 0.55 ? 'tronco' : R() < 0.8 ? 'pernas' : 'pes';
  dano *= TEM.forca(at, ar);   // a Fúria da Mãe (tempera.js)
  const dfs = defesa(o.corpo, parte, ar.classe), fura = ar.fura || 1;   // v66: o furador acha a fresta; a soqueira não passa por chapa
  dano *= 1 - dfs * fura * (critico ? 0.5 : 1) * (at === eu && BIO.tem('fioAzul') ? 0.55 : 1);
  if (ar.mole && (dfs > 0.2 || ehMaquina(o))) dano /= 3;
  if (o === eu && at.inimigo) {   // nenhum golpe sozinho decide a briga: dá para ver o que houve e responder
    const T = at.fera && FERA[at.fera], grande = at.chefe || T && T.grande; if (!at.chefe && !T) dano *= 0.78;
    dano = Math.min(dano, grande ? 0.45 : 0.33); eu.susto = 0.4; eu.ultimo = { nome: at.nome, arma: flecha ? 'flecha' : T ? '' : ar.nome, costas: !deFrente, aberto: critico, fera: !!T, t: G.t };
  }
  if (o === eu || o?.nosso) gastaRoupa(parte, dano, o);
  if (o.fera && FERA[o.fera].placas && deFrente && !critico) { dano *= ar.fura ? 0.9 : ar.mole ? 0.12 : 0.3; if (at === eu && !G.avisou.placas) { G.avisou.placas = 1; aviso('As placas da frente seguram o golpe. Pelos lados e por trás ela é mole.', 3.5); } }
  if (ehMaquina(o)) dano *= 0.8;   // chapa: aguenta mais
  FER.machuca(o, parte === 'pes' ? 'pernas' : parte === 'tronco' && R() < 0.4 ? 'braco' : parte, dano * (forte ? 3 : 2.2) / (o === eu ? 1 : o.vidaMax || 1));   // o braço está na frente do tronco
  if (o === eu) treina('resist', dano * 1.5); else if (o?.nosso) HAB.treinaDele(o, 'resist', dano * 1.5);
  o.vida -= dano / (o.vidaMax || 1); numero(o, dano, critico); if (o === eu && !eu.cara.antiga && (dano > 0.1 || R() < 0.3)) som.grito(PES.voz());   // na voz que você escolheu
  if (ar.enc && ar.enc.includes('raio') && !flecha && o.vida > 0 && R() < 0.14) { aplicaEfeito(o, 'raio', forte || critico); faisca(o.x, o.y - 100, EFEITOS.raio.cor, 10); }   // o vidro de raio encaixado na arma
  if (!flecha) VID.acertou(o, at, dano, ar, forte);   // o que a peça de um procurado faz além do corte (vidas.js)
  if (flecha && at === eu && o.chefe && !o.sub === !eu.sub && dist(o, eu) > 260 && (o.flechadas = (o.flechadas || 0) + 1) >= 2) { o.flechadas = 0; o.investe = G.t + 1.5; }
  if (o.fera && at === eu && !flecha && FERA[o.fera].grande) { o.seguidas = G.t - (o.seguidaT ?? -9) < 1.6 ? (o.seguidas || 0) + 1 : 1; o.seguidaT = G.t; if (o.seguidas >= 3) { o.seguidas = 0; o.firmeAte = G.t + 1.6; } }   // bicho grande não fica parado apanhando: depois de três, nada interrompe o golpe dele
  if (o.boss) (o.mereceu = o.mereceu || { nos: 0, eles: 0 })[at === eu || at.amigo || at.contratado || at === CAO ? 'nos' : 'eles'] += dano;   // de quem é a vitória
  if (ar.classe !== 'clava' && !ehMaquina(o)) o.sangra = clamp(o.sangra + (forte ? 0.28 : 0.15) * (1 - dfs) + (forte && at === eu && ar.classe === 'lamina' && sabe('lamina', 3) ? 0.25 : 0), 0, 1);
  o.equil -= (ar.eq || 0.1) * (forte ? 1.8 : 1) * (critico ? 3 : 1);
  if (forte && at === eu && ar.classe === 'clava' && sabe('clava', 3) && !o.chefe && !(o.fera && FERA[o.fera].grande) && (o.vidaMax || 1) <= 2.4) o.equil = 0;
  if (flecha && at === eu && ar.tonto && !o.chefe && !(o.fera && FERA[o.fera].grande)) o.equil = 0;
  const fixo = SOLO.firme(o), peso = pesoDe(ar), emp = (fixo ? 0.12 : 1) * (forte ? 240 : 130) * (0.6 + peso * 0.8) * (critico ? 1.4 : 1);
  o.vx += ux * emp; o.vy += uy * emp / 1.6;
  if (emp > 190) { const a0 = o.ang; o.ang = angDe(-ux, -uy); arrasta(o, 0.8); o.ang = a0; }   // empurrado: os pés riscam a areia
  const superArmadura = o.estado === 'golpe' && o.acao && (o.acao.tipo === 'forte' || o.chefe) && o.equil > 0;
  if (o.equil <= 0) {   // o equilíbrio quebrou: cambaleia aberto para o contragolpe
    o.equil = o.equilMax; o.estado = 'atordoado'; o.bloqueando = false; o.acao = { t: 0, dur: 0.85 }; o.aberto = 0.85;
    if (naTela(o)) { som.em(o.x).quebra(); faisca(o.x, o.y - 130, '#ffd860', 12); anel(o.x, o.y - 100, '#ffd860', 55); if (at === eu) { G.lento = Math.max(G.lento, 0.18); chuta(ux * 4, uy * 3); } }
  }
  else if (!superArmadura && !(o.firmeAte > G.t) && !(fixo && !forte)) { o.estado = 'dano'; o.bloqueando = false; o.acao = { t: 0, dur: forte ? 0.4 : 0.24 }; }
  if (critico) som.em(o.x).critico(); else if (!ar.mudo) som.em(o.x).acerto(peso, ar.classe !== 'clava');
  G.parada = Math.max(G.parada, critico ? 0.2 : forte ? 0.1 + peso * 0.06 : 0.05 + peso * 0.05);
  // sangue: voa na direção do golpe e fica na areia onde cai
  const nS = (critico ? 22 : forte ? 14 : 8) * (ar.classe === 'clava' ? 0.5 : 1) * (ehMaquina(o) ? 0 : 1);
  if (ehMaquina(o)) { faisca(o.x - ux * 14, o.y - 100, '#ffd27a', critico ? 18 : 10); for (let i = 0; i < 4; i++) G.poeira.push({ x: o.x + entre(-8, 8), y: o.y - entre(70, 110), vx: ux * entre(40, 140), vy: -entre(40, 120), t: 0, v: 1.6, tam: 2, c: [40, 34, 28], cai: true, oleo: true, chao: o.y + entre(0, 30) }); }   // Casco: faísca e pingo de óleo, não sangue
  for (let i = 0; i < nS; i++) G.poeira.push({ x: o.x + entre(-8, 8), y: o.y - entre(70, 110), vx: ux * entre(60, 220) + entre(-40, 40), vy: uy * entre(20, 90) - entre(60, 160), t: 0, v: 1.2, tam: 1 + (R() * 3 | 0), c: R() < 0.7 ? [150, 30, 24] : [110, 20, 16], cai: true, chao: o.y + uy * entre(10, 50) + entre(-6, 6) });
  faisca(o.x - ux * 10, o.y - 95, '#fff', critico ? 14 : 6);
  if (ar.classe === 'clava') for (let i = 0; i < 6; i++) G.poeira.push({ x: o.x + entre(-10, 10), y: o.y - entre(60, 100), vx: ux * entre(40, 120), vy: entre(-60, 0), t: 0, v: entre(0.3, 0.5), tam: 2, c: AREIA[4] });
  if (o === eu || at === eu) { const k = (critico ? 2 : 1) * (3 + peso * 6) * (o === eu ? 1.3 : 1); chuta(ux * k, uy * k * 0.7); }
  if (o === eu) { G.tremor = forte ? 0.3 : 0.18; vibra(forte ? 0.8 : 0.5, 120); }
  else if (at === eu) vibra(0.2 + peso * 0.4, 60 + peso * 60);
  if (ar.desarma && forte && at === eu && o.vida > 0) UTI.desarma(o, ux, uy);
  if (at === eu && !ar.ef && BIO.tem('frascoRaio') && o.vida > 0) { aplicaEfeito(o, 'raio', forte || critico); faisca(o.x, o.y - 100, EFEITOS.raio.cor, 8); }
  if (ar.ef) TEM.acertou(at, o, ar, forte || critico);
  if (o.fera === 'mae' && at === eu) G.can.paz = false;
  if (ar.ef && o.vida > 0) { aplicaEfeito(o, ar.ef, forte || critico, at); faisca(o.x, o.y - 100, EFEITOS[ar.ef].cor, 8); }
  if (o.chefe && o.vida > 0) fasesDoChefe(o);
  if (o.inimigo && !o.fera && at === eu && !flecha && (o.dorme || pelasCostas)) barulhoDoGolpe(o, o.vida > 0 ? 250 : ar.classe === 'clava' || sabe('furtivo', 2) ? 75 : 135);
  if (o.dorme) o.dorme = false;
  if (o.apagado) UTI.acorda(o);
  if (o.inimigo && !o.fera && o.vida > 0) RIV.bateu(o, at);
  if (o === eu && forte) UTI.tranco();
  if (o.inimigo && at === eu) o.leu = Math.min(0.24, (o.leu || 0) + 0.06);   // apanhou do mesmo jeito: vai aprendendo o seu ritmo nesta briga
  if (at && at.cacou > 0) at.cacou = Math.max(0, at.cacou - 3);   // acertou quem fugia: anima a correr mais um pouco
  if (o !== eu) { o.cacou = 0; o.raiva = G.t + 15; o.raivaDe = at; }   // apanhou: briga sem olhar a distância de casa por um tempo
  if (o.vida <= 0) { o.poupado0 = !!ar.poupa && !o.fera; derruba(o, at); }
  else if (protegido(o) && at === eu) EST.agrediu(o);
  else if (o.inimigo && o.ia !== 'luta' && !o.caido) {
    if (nossoOuEu(at)) o.provocou = G.t + 90;   // essa briga foi você que comprou: a escolta não entra
    if (o.grupo === 'patrulha' && amistoso(o)) { for (const x of bandidos) if (x.grupo === 'patrulha' && !x.caido) { x.irritado = true; x.ia = 'luta'; x.viu = 1.2; } mudaFama('imperio', -0.08); }
    else if (EMB.tira(o)) EMB.bateu(o);
    else if (CIN.tira(o)) CIN.bateu(o);
    else if (ARC.tira(o)) ARC.bateu(o);
    else if (VER.tira(o)) VER.bateu(o);
    else if (amistoso(o)) { for (const x of bandidos) if (!x.caido && !x.grupo && dist(x, o) < 700) { x.irritado = true; x.ia = 'luta'; x.viu = 1.2; } mudaFama('bandidos', -0.25); aviso('Você bateu em quem te deixava passar. O bando não esquece.', 3.5); }
    if (TEM.calou(o, at, ar)) return;
    o.ia = 'luta'; o.viu = 1.2;
  }
}
// efeitos das armas raras: veneno, fogo e gelo duram um tempo; sangria e raio são na hora
function aplicaEfeito(o, ef, forte, at) {
  if (o.caido || EFEITOS[ef].banho) return;
  const k = o.chefe ? 0.5 : 1; o.st = o.st || {};
  if (ef === 'sangue') { if (!ehMaquina(o)) o.sangra = clamp(o.sangra + 0.3 * k, 0, 1); }
  else if (ef === 'veneno') o.st.veneno = Math.max(o.st.veneno || 0, 6 * k);
  else if (ef === 'fogo') o.st.fogo = Math.max(o.st.fogo || 0, 3.5 * k);
  else if (ef === 'gelo') { if (!o.chefe) o.st.gelo = Math.max(o.st.gelo || 0, 3); }
  else if (ef === 'raio' && R() < (forte ? 0.75 : 0.35) + (at === eu && !eu.sub && naRegiao('tempestade', eu.x, eu.y) ? 0.15 : 0)) {
    o.equil -= 0.5 * k; faisca(o.x, o.y - 120, '#fff6a0', 14); G.tremor = Math.max(G.tremor, 0.12);
    if (!o.chefe || R() < 0.3) { o.estado = 'atordoado'; o.bloqueando = false; o.acao = { t: 0, dur: 0.45 }; }
  }
  if (o === eu && !G.avisou['ef' + ef]) { G.avisou['ef' + ef] = 1; aviso({ veneno: 'Envenenado: a vida cai aos poucos.', fogo: 'Pegou fogo! Role no chão para apagar.', gelo: 'O frio deixa o corpo lento.', raio: 'O choque te trava por um instante.', sangue: 'O corte é fundo.' }[ef], 2.5); }
}
const COR_EF = { veneno: [134, 194, 60], fogo: [240, 138, 42], gelo: [154, 214, 242] };
function passoEfeitos(f, dt) {
  const st = f.st;
  if (!st) return;
  for (const k in st) { st[k] -= dt; if (st[k] <= 0) delete st[k]; }
  const vm = f.vidaMax || 1;
  if (st.veneno) f.vida -= 0.02 * dt / vm;
  if (st.fogo || st.veneno) { f.arde = (f.arde || 0) + (st.fogo ? 0.045 : 0) * dt + (st.veneno ? 0.02 : 0) * dt; if (f.arde > 0.03) { numero(f, f.arde, false, st.fogo ? '#ff9a3c' : '#a8d850'); f.arde = 0; } }
  if (st.fogo) { f.vida -= 0.045 * dt / vm; if (f.estado === 'rola') st.fogo -= dt * 4; }   // rolar apaga o fogo
  for (const k in COR_EF) if (st[k] && R() < dt * (k === 'fogo' ? 26 : 9) && naTela(f))
    G.poeira.push({ x: f.x + entre(-14, 14), y: f.y - entre(20, 130), vx: entre(-10, 10), vy: k === 'gelo' ? entre(10, 30) : entre(-60, -25), t: 0, v: entre(0.3, 0.6), tam: k === 'fogo' ? 3 : 2, c: COR_EF[k] });
  if (f.vida <= 0 && !f.caido) derruba(f, null);
}
// o chefe na metade da vida: ruge, fica imune um instante, a maça pega fogo e ele bate mais rápido
function furiaDoChefe(o) {
  o.furia = true; o.estado = 'dano'; o.bloqueando = false; o.acao = { t: 0, dur: 1.1 }; o.ifr = 1.1; o.equil = o.equilMax;
  if (o.corpo.eq.arma1) o.corpo.eq.arma1.ef = 'fogo';
  G.flash = 0.5; G.tremor = 0.5; som.erupcao(); vibra(1, 300);
  faisca(o.x, o.y - 120, '#f08a2a', 30);
  cartaz('O Brasa se enfurece', 'A maça pega fogo', urlRetrato('brasa'));
}
// as fases de cada chefe: o Brasa se enfurece na metade; o Capataz apita (vem reforço) e depois perde a paciência
const CHEFES = { brasa: ['Brasa', 'O dono do acampamento', 'brasa'], capataz: ['O Capataz', 'Dono dos túneis das Correntes', 'correntes'] };
function fasesDoChefe(o) {
  if (o.boss !== 'capataz') { if (!o.furia && o.vida < 0.5) furiaDoChefe(o); return; }
  if (!o.apitou && o.vida < 0.66) {
    o.apitou = true; o.estado = 'dano'; o.bloqueando = false; o.acao = { t: 0, dur: 0.9 }; o.ifr = 0.9;
    G.tremor = 0.3; som.alerta(); vibra(0.6, 200);
    cartaz('O Capataz apita', 'Mais dois saem do escuro', urlRetrato('correntes'));
    for (const b of bandidos) if (b.reforco) Object.assign(b, { caido: false, oculto: false, revistado: false, vida: 1, equil: b.equilMax, x: b.casa.x, y: b.casa.y, ia: 'luta', viu: 1.4, estado: 'livre', acao: null, st: {} });
  } else if (o.apitou && !o.furia && o.vida < 0.33) {
    o.furia = true; o.estado = 'dano'; o.bloqueando = false; o.acao = { t: 0, dur: 1 }; o.ifr = 1; o.equil = o.equilMax;
    if (o.corpo.eq.arma1) o.corpo.eq.arma1.ef = 'raio';
    G.flash = 0.4; G.tremor = 0.5; som.erupcao(); vibra(1, 300); faisca(o.x, o.y - 120, '#f4e45a', 26);
    cartaz('O Capataz perde a paciência', 'Bate mais rápido, e cada pancada trava', urlRetrato('correntes'));
  }
}
function cartaz(titulo, sub, foto) {
  $('cartazTitulo').textContent = titulo; $('cartazSub').textContent = sub || '';
  const f = $('cartazFoto'); if (foto) { f.src = foto; f.classList.remove('sem'); } else f.classList.add('sem');
  $('cartaz').classList.remove('on'); void $('cartaz').offsetWidth; $('cartaz').classList.add('on');
}
// ferimentos por parte do corpo (feridas.js): você, quem anda com você, quem briga e os bichos
const machuca = (parte, k) => FER.machuca(eu, parte, k);
// v85: o dano em número em cima de quem apanha (Opções desliga). Vale o mesmo número da ficha da arma
function numero(o, dano, forte = false, cor = null) {
  if (OPC.numeros === false || dano < 0.004 || !naTela(o)) return;
  if (G.nums.length > 40) G.nums.shift();
  G.nums.push({ o, x: o.x + entre(-16, 16), y: o.y - (o.fera ? 70 : 150), t: 0, v: forte ? 1.05 : 0.85, n: Math.max(1, Math.round(dano * 100)), forte, cor: cor || (o === eu || !o.inimigo ? '#ff7a5c' : forte ? '#ffd23c' : '#fff4dc') });
}
function desenhaNumeros(s) {
  if (!G.nums.length) return;
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 3; g.strokeStyle = '#1c130b';
  for (const n of G.nums) {
    const k = n.t / n.v, salta = k < 0.15 ? 0.7 + k * 3.4 : 1.2 - Math.min(0.2, (k - 0.15) * 1.2);
    g.globalAlpha = k > 0.65 ? Math.max(0, 1 - (k - 0.65) / 0.35) : 1; g.font = '700 ' + Math.round((n.forte ? 21 : 15) * salta) + 'px "Alegreya Sans", sans-serif';
    const x = Math.round((n.x - cam.x) / s), y = Math.round((n.y - cam.y) / s - 26 * (1 - (1 - k) * (1 - k)));
    g.strokeText(n.n, x, y); g.fillStyle = n.cor; g.fillText(n.n, x, y);
  }
  g.globalAlpha = 1;
}
function anel(x, y, cor, raio = 60, v = 0.35) { G.aneis.push({ x, y, cor, raio, v, t: 0 }); }
function chuta(x, y) { if (!OPC.tremor) return; G.kick.x = clamp(G.kick.x + x, -14, 14); G.kick.y = clamp(G.kick.y + y, -10, 10); }
function faisca(x, y, c, n) { for (let i = 0; i < n; i++) G.faiscas.push({ x, y, vx: entre(-160, 160), vy: entre(-160, 80), t: 0, v: entre(0.12, 0.28), c }); }
function derruba(o, por) {
  if (SOLO.caiu(o, por)) return;   // no duelo ninguém cai de verdade
  if (o.cravadas) { for (const id in o.cravadas) largaChao(id, o.cravadas[id], null, o.x + entre(-20, 20), o.y + 14); o.cravadas = null; }
  if (o.fera) return caiFera(o, por);
  o.vida = 0; o.caido = true; o.acao = null; o.estado = 'livre'; o.bloqueando = false; o.vx = o.vy = 0; o.apagado = o.amarrado = 0; if (o === eu) UTI.tranco();
  if (o === eu) { if (eu.carrega) soltaCarregado(); CAT.dono(); som.desmaio(); const cela = DES.ondePrende(por); if (cela) return comecaEvento('nocaute', { por: 'correntes', cela, quem: por }); comecaEvento('nocaute', { por: por && por.fera ? 'bicho' : por && por.grupo === 'cascos' ? 'casco' : por && CIN.tira(por) ? 'quartel' : por && ARC.tira(por) ? 'arca' : por && VER.tira(por) ? 'serra' : por && por.duna ? 'duna' : por && por.folha0 ? 'folha' : por && (por.grupo === 'escolta' || por.grupo === 'patrulha') ? 'corpo' : por && por.inimigo ? 'bandido' : 'corpo', quem: por }); return; }
  if (o.nosso) MEMB.tombouDele(o, por);
  if (o.amigo || o.contratado) { o.caidoT = 25; som.grito(); aviso(oNome(o) + ' caiu! ' + (o.ela ? 'Ela' : 'Ele') + ' se levanta se a luta acabar.', 3); return; }
  if (o.guarda) { o.caidoT = 40; o.alvoLuta = null; som.em(o.x).grito(); return; }
  if (o.caravana !== undefined && protegido(o) && por === eu) { o.vida = 0.01; o.caido = false; EST.agrediu(o); o.caido = true; o.vida = 0; }
  som.em(o.x).grito(); o.ia = 'caido'; o.viu = 0; o.st = {}; if (o.inimigo) { CAT.apaga(o); o.caiuT = G.dia; }   // v72: ninguém morre de cair: apaga, e uma hora acorda (cativos.js)
  EST.caiu(o, por); DON.caiu(o, por); EMB.caiu(o, por); CIN.caiu(o, por); ARC.caiu(o, por); VER.caiu(o, por); RIV.caiu(o); FAC.caiu(o, por); RESP.caiu(o, por);
  if (o.grupo === 'escolta') { if (o === eu.trava) outroAlvo(o); if (naTela(o)) aviso('A escolta da Guilda cai.', 2.5); return; }
  setTimeout(() => { if (naTela(o)) { som.acerto(0.9, false); for (let i = 0; i < 16; i++) G.poeira.push({ x: o.x + entre(-40, 40), y: o.y + entre(-6, 6), vx: entre(-90, 90), vy: entre(-60, -10), t: 0, v: entre(0.5, 0.9), tam: 2 + (R() * 3 | 0), c: AREIA[3 + (R() < 0.5 ? 1 : 0)] }); } }, 180);
  const bando = bandidos.filter(b => b.n < 4 || b.acamp), doBando = o.n < 4 || !!o.acamp;
  if (o.chefe || doBando && bando.every(b => b.caido)) G.lento = 0.9;   // câmera lenta no último golpe
  if (o.inimigo && (por === eu || por?.nosso)) setTimeout(() => joca_diz('derrubou', 0.6), 700);
  if (o.inimigo && !doPortao(o)) for (const c of G.contratos.aceitos) if (c.tipo === 'caca' && c.feitos < c.q && ++c.feitos >= c.q) setTimeout(() => aviso('Contrato cumprido: volte ao mural da Ferrugem para receber.', 3.5), 1500);
  if (o.inimigo && !doPortao(o) && o.grupo !== 'cascos' && o.grupo !== 'patrulha' && o.grupo !== 'servico' && !o.arena && (por === eu || amigos().includes(por))) mudaFama('bandidos', -0.04);
  if (o.grupo === 'patrulha' && (por === eu || amigos().includes(por))) { confia(0.06); mudaFama('imperio', -0.04); }   // v54: menos um caçador de gente
  if (o.inimigo && !doPortao(o) && o.grupo !== 'cascos' && o.grupo !== 'patrulha' && G.repBandidos < 0.45) { G.repBandidos += 0.05; mudaFama('ferrugem', 0.03); mudaFama('moradores', 0.02); }
  if (o.grupo === 'raspagem' && (por === eu || amigos().includes(por))) confia(0.12);   // v53: as Fendas ficam sabendo
  outroAlvo(o);
  if (o.boss === 'brasa' && !G.lendas.brasaViva && o.mereceu && o.mereceu.eles > o.mereceu.nos) {   // os guardas é que derrubaram: a maça volta para o dono
    G.lendas.brasaViva = 2; o.corpo.eq.arma1 = null;
    const gd = todosGuardas().filter(x => !x.caido && !x.inimigo).sort((a, b) => dist(a, o) - dist(b, o))[0]; if (gd && dist(gd, o) < 900) setTimeout(() => balao(gd, 'Essa maça tem dono. Vai de volta para o Mestre Ruço.', 3.6, 0), 1600);
  }
  if (o.procurado) { o.acorda = G.t + 480; if (!G.avisou.carregar) { G.avisou.carregar = 1; setTimeout(() => aviso('O ' + o.nome + ' está desacordado, e o cartaz pede ele vivo. Leve até os guardas (os do Posto da Ferrugem ou os do portal do Ponto Final), nas costas ou de mãos presas.', 4.5), 1200); } }
  if (o.boss === 'capataz' || o.boss === 'brasa') PRO.fato(o.boss);
  if (o.boss === 'capataz') { if (!G.q.capataz) G.q.capataz = 1; aviso('O Capataz cai de cara na laje. Lá no salão, os presos começam a bater nas grades.', 4.5); }
  else if (o.boss === 'brasa' && G.q.chefe === 1) { G.q.chefe = 2; aviso(G.lendas.brasaViva === 2 ? 'Os guardas derrubaram o Brasa.' : 'O Brasa caiu. O Mestre Ruço vai querer saber.', 4); }
  else if (doBando && bando.every(b => b.caido)) aviso('O acampamento fica em silêncio.', 3.5);
  else if (o.papel === 'marcado') aviso('O ' + o.nome + ' cai de cara na areia. Ainda respira.', 3.5);
  else if (o.cacado) aviso(o.nome + ' cai. Reviste os bolsos: o Quadro paga pela prova.', 3.5);
  else aviso(o.boss === 'brasa' ? 'O Brasa cai de joelhos e desaba.' : VER.tira(o) ? (o === VER.dona ? 'A Dona Serra senta devagar no chão, olhando a própria mão.' : 'O serrador cai em cima da serragem.') : ARC.tira(o) ? 'O elmo dourado rola pelo chão, tinindo.' : CIN.tira(o) ? 'O soldado cai, e a chapa dele bate no chão feito panela.' : o.grupo === 'patrulha' ? 'O caçador das Correntes cai na areia.' : o.grupo === 'correntes' ? 'O homem das Correntes cai e a corrente da cintura tilinta na laje.' : o.grupo === 'raspagem' ? 'O raspador cai, e o sal range debaixo dele.' : o.grupo === 'cascos' ? 'O Casco desaba numa chuva de faíscas e fica estalando no chão.' : 'O bandido cai, apagado.', 2.5);
}
// ---------- a evolução do personagem (v67): a tabela, o ritmo e o que o corpo aprende moram em habilidades.js ----------
const HAB = criaHabilidades({ classe: j => armaDe(j).classe, G, eu, R, som, aviso, balao, dist, nossos: NOSSOS, bandidos, cao: () => CAO, merc: () => merc(), amigos: () => amigos(), oNome, protegido, maquinaE: b => ehMaquina(b), maquina: () => raca().maquina, get LOJAS() { return LOJAS; }, LUGAR,
  vibra: () => vibra(0.4, 90), clima: () => G.clima, briga: () => [...bandidos, ...ferasBravas()].some(o => !o.caido && o.ia === 'luta' && dist(o, eu) < 700), pesoDe: j => pesoTotal({ grade: j.corpo.grade, eq: {} }), passaHoras: h => passaTempo(h * 60),
  aguas: () => [...AGUAS.map(k => LUGAR[k]), ...AGUAS_NOVAS()], temMapa: (x, y) => { const g = regiaoEm(x, y, 1); return !(g && g.id === 'dunas') && !DUN.semMapa() && !VAZ.papelBranco(x, y); }, visto: (x, y) => G.visto[Math.floor(y / CEL) * GW + Math.floor(x / CEL)], descobre: (x, y, r) => descobre(G.visto, x, y, r),
  rumo: p => ['para o leste', 'para o sudeste', 'para o sul', 'para o sudoeste', 'para o oeste', 'para o noroeste', 'para o norte', 'para o nordeste'][(Math.round(Math.atan2(p.y - eu.y, p.x - eu.x) * 4 / Math.PI) + 8) % 8] });
const { tv, tk, treina, sabe } = HAB;
// os efeitos que valem sempre (chamado a cada passo do jogador)
function efeitosTreino() {
  eu.corpo.bonusKg = Math.round(tk('forca') * 0.7) + (raca().maquina ? 14 : 0) + MEMB.kg(eu);   // o Casco carrega mais
  const vm = 1 + tk('resist') * 0.02;
  if (eu.vidaMax !== vm) eu.vidaMax = vm;
}
const treinoMulDano = HAB.dano;
// cada passo, um pouco: peso, corrida e passos furtivos
function passoTreino(dt) {
  if (eu.caido || eu.estado !== 'livre') return;
  const andando = Math.hypot(eu.vx, eu.vy) > (eu.carrega ? 12 : 30), kg = CAR.total() / Math.max(1, cargaMax(eu.corpo));
  if (andando && kg > 0.6) treina('forca', dt * 0.004 * Math.min(1.5, kg));
  if (andando && eu.correndo) { treina('agil', dt * 0.0015); if (eu.fol < 0.3) treina('resist', dt * 0.004); }
  if (andando && eu.agachado && [...bandidos, ...ferasBravas()].some(o => !o.caido && o.ia !== 'luta' && dist(o, eu) < 700)) treina('furtivo', dt * 0.012);
}
// cada lutador, a cada passo: golpe, rolamento, dano, fôlego, equilíbrio e sangue
function passoLutador(f, dt) {
  if (f.caido) return;
  if (f.sangra && ehMaquina(f)) f.sangra = 0;
  if (f.furtivo > 0) { f.furtivo -= dt; if (f.furtivoEm && Math.hypot(f.x - f.furtivoEm.x, f.y - f.furtivoEm.y) > 700) f.furtivo = 0; }   // fingiu de morto: só vale ali, enquanto se afasta
  passoEfeitos(f, dt); FER.passa(f, dt);
  if (f.caido) return;
  if (f.st && f.st.gelo) dt *= 0.62;
  f.ifr = Math.max(0, f.ifr - dt); if (f.susto > 0) f.susto -= dt; f.aberto = Math.max(0, f.aberto - dt);
  f.folPausa -= dt;
  const pesado = f === eu ? CAR.total() > cargaMax(eu.corpo) * 0.8 : (!!f.nosso || !!f.contratado) && COM.pesado(f);
  if (f.folPausa <= 0 && f.estado !== 'golpe' && f.estado !== 'rola' && !f.correndo) f.fol = Math.min(1, f.fol + (f.bloqueando ? 0.12 : pesado ? 0.3 : 0.46) * dt * (f === eu ? (1 + tk('resist') * 0.015) * (G.clima && G.clima.reg === 'cinzas' ? CIN.folego() : 1) : 1) * FER.folego(f) * (f?.nosso ? 1 + (HAB.nivelDele(f, 'resist') - 1) * 0.015 : 1) * (f === eu ? 1 - 0.5 * (G.clima ? G.clima.frio : 0) : 1));
  if (f.estado !== 'golpe') f.equil = Math.min(f.equilMax, f.equil + 0.25 * dt);
  if (f === eu) {   // o aparo é de quem espera a hora: soltar e apertar sem parar só cansa
    if (f.bloqueando && !(f.blT > 0)) f.blVale = G.t - (f.blFim ?? -9) > 0.28;
    if (!f.bloqueando && f.blT > 0) { f.blFim = G.t; if (!f.blVale) f.fol = Math.max(0, f.fol - 0.03); }
  }
  if (f.bloqueando) f.blT += dt; else f.blT = 0;
  const a = f.acao;
  if (f.estado === 'golpe') {
    if (a.segura && a.t < a.dur * a.g.ativo[0] * 0.95) {   // golpe forte segurado: carrega
      const segurando = f === eu ? !G.semMao && A.forteSegura() : (f.segurarAte || 0) > a.carga;
      if (segurando && a.carga < 1 && a.t >= a.dur * a.g.ativo[0] * 0.6) { a.carga = Math.min(1, a.carga + dt / 0.7); if (R() < 0.4) faisca(f.x + Math.sin(f.ang) * 20, f.y - 150, '#ffd860', 1); }
      else { if (a.t >= a.dur * a.g.ativo[0] * 0.6) a.segura = false; a.t += dt; }
    } else a.t += dt * (f.inimigo && a.t < a.dur * a.g.ativo[0] ? (f.chefe ? 0.78 : 0.7) : 1);   // quem ataca você arma o golpe mais devagar do que solta
    const k = a.t / a.dur;
    if (k < a.g.ativo[1]) { const v = a.g.passo * (1 - k / a.g.ativo[1]) * (1 + a.carga * 0.3); f.vx = Math.sin(f.ang) * v; f.vy = Math.cos(f.ang) * v / 1.6; }
    else if (f === eu && a.tipo === 'leve' && !f.buffer && k < 0.85 && armaDe(f).classe === 'lanca' && sabe('lanca', 2)) { f.vx = -Math.sin(f.ang) * 150; f.vy = -Math.cos(f.ang) * 150 / 1.6; }   // v67: fura e volta
    else { f.vx *= Math.pow(0.001, dt); f.vy *= Math.pow(0.001, dt); }
    if (k >= a.g.ativo[0] && k <= a.g.ativo[1]) { acerta(f); rastro(f, a, k); }
    if (a.g.dois && !a.dois && k >= a.g.dois) { a.dois = true; som.em(f.x).vento_golpe(0.15); segundoCorte(f, a); }
    if (a.rastro) for (const p of a.rastro) p.t += dt;
    if (k >= a.g.ativo[0] && !a.zuniu) {
      a.zuniu = 1; const ar = armaDe(f), peso = pesoDe(ar);
      if (!G.lento || f === eu || naTela(f)) som.em(f.x).vento_golpe(peso);
      if (a.tipo === 'forte' || a.tipo === 'corrida') arrasta(f, 0.6 + peso);
      if (a.tipo === 'forte' && ar.classe === 'clava' && naTela(f)) {   // a pancada pesada bate no chão: poeira em roda
        const px = f.x + Math.sin(f.ang) * ar.alc * 0.7, py = f.y + Math.cos(f.ang) * ar.alc * 0.4;
        for (let i = 0; i < 18; i++) { const an = i / 18 * 6.283; G.poeira.push({ x: px, y: py, vx: Math.cos(an) * entre(60, 140), vy: Math.sin(an) * entre(25, 60) - 20, t: 0, v: entre(0.4, 0.7), tam: 2 + (R() * 3 | 0), c: AREIA[3 + (R() < 0.5 ? 1 : 0)] }); }
        if (Math.hypot(f.x - eu.x, f.y - eu.y) < 500) { G.tremor = Math.max(G.tremor, 0.14); chuta(Math.sin(f.ang) * 2, 3); }
      }
    }
    if (f.buffer && k >= 0.78) {   // golpe guardado: emenda no combo
      const b = f.buffer; f.buffer = null;
      f.estado = 'livre'; f.acao = null;
      if (b === 'rola') { comecaRola(f, ...(f.rolaDir || [])); return; }
      if (b === 'forte') { comecaGolpe(f, 'forte'); return; }
      comecaGolpe(f, 'leve', a.tipo === 'leve' && a.n + 1 < levesDe(f).length ? a.n + 1 : 0); return;
    }
    if (k >= 1) { f.estado = 'livre'; f.acao = null; }
  } else if (f.estado === 'rola') {
    a.t += dt;
    const k = a.t / a.dur, v = a.vel * (k < 0.7 || f === eu && sabe('esquiva', 1) ? 1 : Math.max(0, 1 - (k - 0.7) / 0.3));
    f.vx = a.dx * v; f.vy = a.dy * v * 0.78;
    f.ifr = k > 0.06 && k < (pesado ? 0.4 : 0.62) ? 0.02 : 0;
    if (f.buffer === 'golpe' && k >= (f === eu && sabe(armaDe(eu).classe === 'lamina' ? 'lamina' : '', 2) ? 0.6 : 0.82)) { f.buffer = null; f.estado = 'livre'; f.acao = null; comecaGolpe(f, 'leve', 0); return; }
    if (k >= 1) { f.estado = 'livre'; f.acao = null; }
  } else if (f.estado === 'dano' || f.estado === 'atordoado') {
    a.t += dt; f.vx *= Math.pow(0.002, dt); f.vy *= Math.pow(0.002, dt);
    if (a.t >= a.dur) { f.estado = 'livre'; f.acao = null; }
  } else if (f.estado === 'puxa') {
    a.t += dt; { const cheia = a.puxa === 1; a.puxa = Math.min(1, a.t / ((armaDe(f).puxa || 0.8) * (f === eu && sabe(armaDe(eu).tiro ? 'arremesso' : 'arco', 2) ? 0.69 : 1))); if (f === eu && a.puxa === 1 && !cheia) { vibra(0.15, 40); som.bloqueio(0.04); } }
    const segura = f === eu ? !G.semMao && (A.golpeSegura() || A.forteSegura()) : a.t < (f.puxarAte || 0.8);
    if (!segura) soltaFlecha(f);
  } else if (f.estado === 'solta') {
    a.t += dt; if (a.t >= (a.dur || 0.3)) { f.estado = 'livre'; f.acao = null; if (f === eu && f.corpo.eq.arma1 && f.corpo.eq.arma1.solta && !G.semMao && A.golpeSegura() && flechasNa(f.corpo.grade)) comecaArco(f); }   // besta: continuou segurando, já arma de novo
  } else if (f.estado === 'arma') {
    f.vx = f.vy = 0; f.anda = false;
    if (Math.floor(a.t / 0.32) !== Math.floor((a.t + dt) / 0.32) && naTela(f)) som.em(f.x).passo(false, 'pedra');   // a catraca
    a.t += dt; if (a.t >= a.dur) { if (f.corpo.eq.arma1) f.corpo.eq.arma1.solta = false; f.estado = 'livre'; f.acao = null; if (naTela(f)) som.em(f.x).bloqueio(0.25); if (f === eu) { vibra(0.3, 60); aviso('Armada.', 1); } }
  }
  sangramento(f, dt);
}
function comecaRola(f, dx, dy) {
  if (f.fol <= 0.02 || f.caido || f.amarrado > G.t || f.estado === 'atordoado' || f.estado === 'dano' && !(f === eu && sabe('esquiva', 3))) return false;
  if (!dx && !dy) { dx = -Math.sin(f.ang); dy = -Math.cos(f.ang) / 1.6; }   // sem direção: rola para trás
  const pulo = MEMB.rola(f); if (!pulo) { if (f === eu) som.nao(); return false; }   // no chão não se rola
  const d = Math.hypot(dx, dy) || 1; dx /= d; dy /= d;
  const pesado = f === eu ? pesoTotal(eu.corpo) > cargaMax(eu.corpo) * 0.8 : (!!f.nosso || !!f.contratado) && COM.pesado(f);
  f.fol -= (pesado ? 0.3 : 0.2) * (f === eu ? 1 - tk('agil') * 0.008 - tk('esquiva') * 0.006 : f?.nosso ? 1 - (HAB.nivelDele(f, 'esquiva') - 1) * 0.008 : 1) * (ehMaquina(f) ? 1.5 : 1) * (f === eu && armaDe(eu).leve ? 0.67 : 1); f.folPausa = f === eu && sabe('esquiva', 1) ? 0.35 : 0.6;   // Casco rola mal
  if (f === eu) treina('agil', 0.04); else if (f?.nosso) { HAB.treinaDele(f, 'agil', 0.04); HAB.treinaDele(f, 'esquiva', 0.05); }
  f.estado = 'rola'; f.bloqueando = false; f.agachado = false;
  f.acao = { t: 0, dur: pesado ? 0.7 : 0.55, vel: (pesado ? 230 : f === eu && escudoNoBraco(eu.corpo) ? 265 : 330) * pulo, dx, dy };
  if (!f.trava) { f.ang = angDe(dx, dy); f.dir = dirDe(f.ang); }
  som.rola();
  for (let i = 0; i < 6; i++) G.poeira.push({ x: f.x + entre(-12, 12), y: f.y - 2, vx: -dx * entre(20, 60), vy: entre(-30, -5), t: 0, v: entre(0.4, 0.7), tam: 2 + (R() * 3 | 0), c: AREIA[3] });
  return true;
}
function sangramento(p, dt) {
  if (p.caido || p.sangra <= 0) return;
  p.vida -= p.sangra * 0.022 * dt / (p.vidaMax || 1);
  p.sangra = Math.max(0, p.sangra - 0.006 * dt);
  if (R() < p.sangra * 3 * dt) G.sangue.push({ x: p.x + entre(-10, 10), y: p.y + entre(-3, 3), t: 0, tam: 1 + (R() * 3 | 0), oleo: p === eu && !!raca().maquina });
  if (G.sangue.length > 260) G.sangue.shift();
  if (p.vida <= 0) derruba(p, null);
}
// anda com aceleração (nada de parar seco) e vira o corpo aos poucos
function anda(f, vxAlvo, vyAlvo, dt, virar = true) {
  if (f.desvio > 0) { const s = f.ladoDesvio; [vxAlvo, vyAlvo] = [vxAlvo * 0.3 - vyAlvo * s * 1.1, vyAlvo * 0.3 + vxAlvo * s * 0.9]; }
  if (f.st && f.st.gelo) { vxAlvo *= 0.55; vyAlvo *= 0.55; }
  if (f.lento) { vxAlvo *= f.lento; vyAlvo *= f.lento; }
  if (f.ferida && f !== eu && !f?.nosso && !f.contratado) { const m = FER.passo(f); vxAlvo *= m; vyAlvo *= m; }   // (vocês têm a conta de vocês)
  if (f.amarrado > G.t) vxAlvo = vyAlvo = 0;   // v66: as boleadeiras nas pernas
  const k = 1 - Math.pow(0.00005, dt);
  f.vx += (vxAlvo - f.vx) * k; f.vy += (vyAlvo - f.vy) * k;
  if (virar && Math.hypot(vxAlvo, vyAlvo) > 5) {
    const alvo = angDe(vxAlvo, vyAlvo / 0.78), d = difAng(f.ang, alvo);
    f.ang += clamp(d, -14 * dt, 14 * dt); f.dir = dirDe(f.ang);
  }
}
function move(f, dt) {
  const x0 = f.x, y0 = f.y, quer = Math.hypot(f.vx, f.vy);
  f.x += f.vx * dt; f.y += f.vy * dt;
  if (!Number.isFinite(f.x + f.y)) { f.x = Number.isFinite(x0) ? x0 : f.casa ? f.casa.x : eu.x; f.y = Number.isFinite(y0) ? y0 : f.casa ? f.casa.y : eu.y; f.vx = f.vy = 0; }
  empurra(f, M.coisas, gente);
  // preso numa pedra, num barril ou na jaula: depois de um instante, contorna pelo lado
  if (f !== eu && quer > 60 && Math.hypot(f.x - x0, f.y - y0) < quer * dt * 0.35) f.bloqT = (f.bloqT || 0) + dt; else f.bloqT = Math.max(0, (f.bloqT || 0) - dt);
  if (f.bloqT > 0.35 && !(f.desvio > 0)) { f.desvio = 0.6; f.ladoDesvio = R() < 0.5 ? -1 : 1; f.bloqT = 0; }
  if (f.desvio > 0) f.desvio -= dt;
  if (f === eu && !f.sub && quer > 60 && (f.y < 192 || f.x < 42 || f.y > MH - 14 || f.x > MW - 42) && G.t > (G.borda || 0)) { G.borda = G.t + 30; aviso('Daqui para lá é areia sem nome. Nem a Guilda passa.', 3); }
  const v = Math.hypot(f.vx, f.vy / 0.78);
  f.anda = (f.estado === 'livre' || f === eu && f.estado === 'enfaixa') && v > 14;
  f.correndo = f.anda && v > 130;
  const antes = Math.floor(f.ph) % 8;
  if (f.anda) {
    const T = PASSO_Q[f.dir] || PASSO_Q[0], pre = f === eu && passoDeCarga(T, f.dir) ? 'carrega' : f.correndo ? 'corre' : 'passo';
    // perna machucada: sai rápido de cima dela e se apoia mais tempo na boa (manca do lado certo)
    // (com o desenho do ferido na tela, a passada já é a dele)
    const W = FER.passada(f), lado = !W && f.ferida && !f.fera && f.ferida.pernas > 0.4 && !f.correndo ? (f.ferida.lado === 'd' ? 'pd' : 'pe') : null;
    let falta = dt * Math.hypot(f.vx, f.vy);
    if (MEMB.arrasta(f)) {   // se arrastando: o corpo risca a areia, sem pegada
      const k = Math.floor(f.ph / 2); f.ph += falta / MEMB.PASSO_R; falta = 0;
      if (Math.floor(f.ph / 2) !== k) { arrasta(f, 0.35); if (f === eu) som.passo(false, 'areia'); }
    }
    if (W && !W.d) { f.ph += falta / FER.passoDoBicho(f, W); falta = 0; }
    if (f.fera && falta) {   // bicho: passo por igual, no tamanho da perna de cada um
      const a = f.dir * Math.PI / 4, N = arteDe(f) && ARTE.BICHOS[f.arte], p = PASSADA[f.dir] || { passo: 14, corre: 22 };
      f.ph += falta / (N ? N[f.correndo ? 1 : 0] * Math.hypot(Math.sin(a), 0.5 * Math.cos(a)) : f.correndo ? p.corre : p.passo); falta = 0;
    }
    for (let n = 0; n < 4 && falta > 0; n++) {
      const i = Math.floor(f.ph) % 8, fr = f.ph - Math.floor(f.ph);
      const d = W ? W.d[i] : T[pre][i] * (lado ? (T[pre + 'Apoio'][i] === lado ? 1.9 : 0.62) : 1), resta = (1 - fr) * d;
      if (falta < resta) { f.ph += falta / d; falta = 0; } else { f.ph = Math.floor(f.ph) + 1; falta -= resta; }
    }
    f.manca = lado && T[pre + 'Apoio'][Math.floor(f.ph) % 8] === lado ? 2 : 0;   // em cima da perna ruim, o corpo afunda
    const col = Math.floor(f.ph) % 8;
    if (MEMB.arrasta(f)) f.manca = 0;
    else if (W) { if (col !== antes && !f.fera) { const a = W.apoio[col]; if (a !== 'ar' && a !== W.apoio[antes]) pisa(f, a, col); } }
    else if (col !== antes && !f.fera) for (const pe of ['pe', 'pd']) if (col === PISA[pe]) pisa(f, pe, col);
  }
  // freada da corrida: a areia espirra para a frente
  if (f.correu > 0.25 && v < 50 && f.estado === 'livre') { arrasta(f, 1); f.correu = 0; }
  f.correu = f.correndo ? (f.correu || 0) + dt : Math.max(0, (f.correu || 0) - dt * 3);
}
// um pé toca a areia: pegada, poeira e som (o pé fica onde o Blender diz que ele está naquele quadro)
// com alguém nas costas o passo é mais curto: a passada dele, medida no Blender (chega com o desenho)
function passoDeCarga(T, dir) {
  if (!eu.carrega || !eu.carrega.carregado || !CAR.pronto()) return false;
  if (!T.carrega) {
    const I = HEROI.passosDaCarga(corpoEu()), A = I.ancoras[I.linhas[dir]], a = dir * Math.PI / 4, ux = Math.sin(a), uy = Math.cos(a), d = [], apoio = [];
    for (let i = 1; i <= 8; i++) { const j = i % 8 + 1, tras = k => -((A['carrega' + j][k][0] - A['carrega' + i][k][0]) * ux + (A['carrega' + j][k][1] - A['carrega' + i][k][1]) * uy), e = tras('pe'), dd = tras('pd'); d.push(Math.max(1.5, e, dd)); apoio.push(e >= dd ? 'pe' : 'pd'); }
    T.carrega = d; T.carregaApoio = apoio;
  }
  return true;
}
function pisa(f, pe, col) {
  if (f.oculto || !naTela(f)) return;
  const a = EXTRAS_INFO.ancoras[EXTRAS_INFO.linhas[f.dir]][(f.correndo ? 'corre' : 'passo') + (col + 1)];
  const x = f.x + a[pe][0], y = f.y + Math.max(-6, a[pe][1]) * 0.3;
  const C = IMS.chaoEm(x, y, f.sub), sal = C.tipo === 'sal';
  const arrasto = f.ferTipo === 'mancae' && pe === 'pe' || f.ferTipo === 'mancad' && pe === 'pd';   // a perna ruim risca o chão
  if (C.marca) G.pegadas.push({ x, y, t: 0, ang: f.ang, sal, ...(arrasto ? { risco: true } : {}), ...(typeof C.marca === 'object' ? { cor: C.marca } : {}) });
  if (G.pegadas.length > 340) G.pegadas.shift();
  const n = f.correndo || f === eu && eu.carrega ? 7 : f.agachado ? 1 : 3, cor = C.po || AREIA[3 + (R() < 0.4 ? 1 : 0)];
  if (C.tipo !== 'tabua') for (let i = 0; i < (C.tipo === 'pedra' ? n >> 1 : n); i++) G.poeira.push({ x: x + entre(-6, 6), y: y - 1, vx: entre(-24, 24) - f.vx * (f.correndo ? 0.35 : 0.12), vy: entre(-30, -6), t: 0, v: entre(0.35, 0.7), tam: 1 + (R() * (f.correndo ? 3 : 2) | 0), c: cor });
  if (f === eu && !eu.agachado && !UTI.mudo()) som.passo(f.correndo, C.tipo, eu.carrega ? 2.2 : 1);
  else if (f !== eu && Math.hypot(f.x - eu.x, f.y - eu.y) < 420) som.em(f.x).passo(f.correndo, C.tipo, 0.35);
}
// arrastar os pés (freada, golpe com avanço): um leque de areia na frente
function arrasta(f, forca) {
  if (!naTela(f)) return;
  const fx = Math.sin(f.ang), fy = Math.cos(f.ang);
  for (let i = 0; i < 9 * forca; i++) G.poeira.push({ x: f.x + fx * 14 + entre(-8, 8), y: f.y + fy * 6, vx: fx * entre(40, 120) + entre(-30, 30), vy: fy * entre(20, 60) - entre(10, 50), t: 0, v: entre(0.35, 0.75), tam: 1 + (R() * 3 | 0), c: AREIA[3 + (R() < 0.5 ? 1 : 0)] });
  if (!naLaje(f.x, f.y)) G.pegadas.push({ x: f.x + fx * 8, y: f.y + fy * 4, t: 0, ang: f.ang, risco: true });
}

// ---------- bandidos: rodeiam, esperam a hora, fazem combo, bloqueiam, rolam, atiram e fogem ----------
// o Sarko comenta o que acontece, num balão em cima da cabeça (de vez em quando, sem repetir em seguida)
const FALAS_JOCA = { joca: {
  derrubou: ['Esse dorme até tarde.', 'Um a menos na fila.', 'Bem feito.'],
  minera: ['Pedra é igual sal: bate no veio, não na força.', 'Já puxei coisa pior que isso.', 'Barulho. Alguém vai ouvir.'],
  noite: ['O frio vem. Fogo, logo.', 'De noite meu sangue engrossa.'],
  ferido: ['Teu sangue tá fugindo. Amarra.', 'Para. Respira. Enfaixa.'],
  luta: ['Costas com costas!', 'Eles vêm pelos dois lados!', 'Meu lado cego é o esquerdo. Cobre!'],
  calango: ['Um primo pequeno. Não olha assim, eu também como.', 'Quieto. Ele sente o passo.'],
}, joca2: {
  derrubou: ['Esse aí não levanta tão cedo.', 'Boa! Mais um.', 'Bem feito.'],
  minera: ['Deixa que eu carrego as pedras.', 'Bate firme, que ela cede.', 'Barulho danado, hein.'],
  noite: ['Tá escurecendo. Melhor perto da luz.', 'À noite o deserto tem dono.'],
  ferido: ['Tá sangrando! Enfaixa isso.', 'Calma, respira. Enfaixa.'],
  luta: ['Lá vêm eles!', 'Fica do meu lado!', 'De novo não, minha gente...'],
  calango: ['Calango! Corre que ele corre mais.', 'Esse dá um bom almoço.'],
} };
function joca_diz(tipo, chance = 1) {
  const quem = soltos().filter(j => !j.caido && !!j.sub === !!eu.sub && dist(j, eu) < 900 && G.t >= (j.calaAte || 0)), j = quem[R() * quem.length | 0];   // um fala, o outro escuta
  if (!j || (G.balao && G.balao.t < 2.6) || R() > chance || PRO.fila().length) return;
  const l = FALAS_JOCA[j.nosso][tipo]; G.balao = { p: j, txt: l[R() * l.length | 0], t: 0 }; j.calaAte = G.t + 9;
}
let balaoT = 0; const CAIXAS = [];   // o tempo é o do mundo, não o da tela: numa tela de 144 quadros os balões sumiam antes de dar para ler (02/01/2027)
function desenhaBalao() {
  const b = G.balao, dt = clamp(G.t - balaoT, 0, 0.1); balaoT = G.t; CAIXAS.length = 0;
  if (b && !b.p.preso && !b.p.oculto) { b.t += dt; if (b.t > 3.2) G.balao = null; else umBalao(b.p, b.txt, b.t, 3.2); }
  const l = G.baloes = (G.baloes || []).filter(o => (o.t += dt) < o.v);
  for (const o of l) if (o.t > 0 && !o.p.oculto && !l.some(q => q !== o && q.p === o.p && q.t > 0 && q.t < o.t)) umBalao(o.p, o.txt, o.t, o.v);   // a mesma pessoa diz uma coisa por vez: vale a última
}
// balão de fala sobre alguém (o Sarko e a gente da cidade)
function balao(p, txt, v = 3, atraso = R() * 0.8) { txt = PES.trata(txt); (G.baloes = G.baloes || []).push({ p, txt, t: -atraso, v }); }
function umBalao(p, txt, t, v) {
  const k = t < 0.15 ? t / 0.15 : t > v - 0.4 ? (v - t) / 0.4 : 1;
  const fs = Math.max(8, Math.round(17 / TELA.esc)), h = fs + 7;   // a letra fica do mesmo tamanho na tela em qualquer zoom
  g.font = '500 ' + fs + 'px "Alegreya Sans", sans-serif';
  const w = Math.ceil(g.measureText(txt).width) + 12, x = Math.round(clamp(p.x - w / 2, cam.x + 4, cam.x + VW - w - 4)); let y = Math.round(p.y) - 188 - h; const y0 = y;
  for (let i = 0; i < 4; i++) { const c = CAIXAS.find(c => x < c[0] + c[2] && c[0] < x + w && y < c[1] + c[3] + 5 && c[1] < y + h + 5); if (!c) break; y = c[1] - h - 6; }   // dois perto um do outro: um balão sobe
  CAIXAS.push([x, y, w, h]);
  g.globalAlpha = k;
  g.fillStyle = 'rgba(30,20,12,.88)'; g.fillRect(x, y, w, h); if (y === y0) g.fillRect(Math.round(p.x) - 2, y + h, 5, 4);
  g.fillStyle = '#6e4e2e'; g.fillRect(x, y, w, 1);
  g.fillStyle = '#f0e2c0'; g.textBaseline = 'middle'; g.fillText(txt, x + 6, y + h / 2 + 1);
  g.globalAlpha = 1;
}
// ---------- v47: ordens de combate para a equipe (o Sarko e o contratado) ----------
// Cada companheiro tem uma tática (como briga) além do modo (segue ou espera). O Sarko tem mochila própria: o arco e as
// flechas para brigar de longe vêm dela.
const TATICAS = {
  junto: ['Briga junto', 'Bate em quem estiver brigando perto de você. O jeito de sempre.'],
  frente: ['Linha de frente', 'Vai na frente, segura quem vem para cima de você e chama a briga para si. Você fica atrás.'],
  longe: ['De longe, com arco', 'Fica afastado e atira. Precisa de um arco e de flechas na mochila dele.'],
  protege: ['Protege você', 'Fica colado em você e só bate em quem estiver te atacando.'],
  recua: ['Fica fora da briga', 'Não briga: fica atrás de você, longe da confusão, e só se defende.'],
};
const ehArco = it => !!it && ITENS[it.id].classe === 'arco';
const temArco = c => ehArco(c.corpo.eq.arma1) || ehArco(c.corpo.eq.arma2);
const flechasDe = c => c.nosso ? flechasNa(c.corpo.grade) : 99;   // os contratados trazem as próprias flechas
function podeTatica(c, t) {
  if (t === 'longe' && c?.nosso && MEMB.nivel(c, 'braco') && MEMB.naoUsa(c, { id: 'arco' })) return 'Com esse braço ele não puxa a corda.';
  if (t === 'longe' && c?.nosso && (!temArco(c) || !flechasDe(c))) return 'Ele precisa de um arco e de flechas na mochila dele.';
  if (t === 'longe' && !c?.nosso && c.estilo !== 'arco') return (c.ela ? 'Ela' : 'Ele') + ' não usa arco.';
  if (t === 'frente' && !c?.nosso && c.estilo === 'arco') return 'Arqueiro não segura linha: ' + (c.ela ? 'ela' : 'ele') + ' cai na primeira pancada.';
  return null;
}
const ehArma = it => !!it && ITENS[it.id].tipo === 'arma';
// põe na mão a arma certa para a tática (o arco para brigar de longe, a de perto para o resto)
function armaPraTatica(j) {
  const eq = j.corpo.eq;
  if (j?.nosso) {
    for (const s of ['arma1', 'arma2']) if (eq[s] && MEMB.naoUsa(j, eq[s])) MEMB.larga(j);
    const quer = j.tatica === 'longe' && flechasDe(j) > 0;
    if (quer && !ehArco(eq.arma1) && ehArco(eq.arma2)) [eq.arma1, eq.arma2] = [eq.arma2, eq.arma1];
    if (!quer && ehArco(eq.arma1) && ehArma(eq.arma2) && !ehArco(eq.arma2)) [eq.arma1, eq.arma2] = [eq.arma2, eq.arma1];
    if (j.tatica === 'longe' && !flechasDe(j) && !j.semFlecha) { j.semFlecha = true; balao(j, 'Acabaram as flechas! Vou no braço.', 2.4, 0); }
    if (flechasDe(j)) j.semFlecha = false;
    j.estilo = ehArco(eq.arma1) ? 'arco' : null;
  }
}
// cada um dos dois arruma o que tem: a melhor arma de perto na mão, o arco nas costas (ou o contrário, se a ordem é de longe)
function arrumaJoca(joca = NOSSOS[0]) {
  const c = joca.corpo, g = c.grade, eq = c.eq;
  const armas = g.l.filter(e => ITENS[e.it.id].tipo === 'arma' && !ITENS[e.it.id].ferramenta && !ITENS[e.it.id].soEu && !MEMB.naoUsa(joca, e.it));
  const perto = armas.filter(e => !ehArco(e.it)).sort((a, b) => armaDoItem(b.it).dano - armaDoItem(a.it).dano)[0];
  const arco = armas.filter(e => ehArco(e.it)).sort((a, b) => armaDoItem(b.it).dano - armaDoItem(a.it).dano)[0];
  if (joca.escolheu) {   // você escolheu as armas dele: ele só completa a mão que ficou vazia
    for (const [e, slot] of [[perto, 'arma1'], [arco, 'arma2']]) if (e && !eq[slot]) { g.l.splice(g.l.indexOf(e), 1); eq[slot] = e.it; }
    if (joca.tatica === 'longe' && podeTatica(joca, 'longe')) joca.tatica = 'junto';
    return armaPraTatica(joca);
  }
  // o que está na mão volta a contar: a melhor de perto vai na mão, o arco nas costas, o resto fica na mochila
  const naMao = [eq.arma1, eq.arma2].filter(Boolean); eq.arma1 = eq.arma2 = null;
  for (const it of naMao) { const bate = ehArco(it) ? arco : perto;
    if (!bate || (ehArco(it) ? false : armaDoItem(it).dano >= armaDoItem(bate.it).dano)) { if (ehArco(it) ? !eq.arma2 : !eq.arma1) eq[ehArco(it) ? 'arma2' : 'arma1'] = it; else if (guardaIt(g, it) > 0) largaChao(it.id, 1, it); }
    else if (guardaIt(g, it) > 0) largaChao(it.id, 1, it); }
  for (const [e, slot] of [[perto, 'arma1'], [arco, 'arma2']]) if (e && !eq[slot]) { g.l.splice(g.l.indexOf(e), 1); eq[slot] = e.it; }
  if (!eq.arma1 && eq.arma2) [eq.arma1, eq.arma2] = [eq.arma2, eq.arma1];
  if (joca.tatica === 'longe' && podeTatica(joca, 'longe')) joca.tatica = 'junto';
  armaPraTatica(joca);
}
// abrir a mochila do Sarko: o menu do personagem, já nele, com a sua mochila ao lado para passar as coisas
function mochilaDoJoca(j = joca) { const J = ctxPainel.deles().find(d => d.quem === j.nosso), nao = J ? J.porque : 'O ' + j.nome + ' ainda está preso.'; if (nao) { som.nao(); aviso(nao, 2.4); return; } abrePainel(ctxPainel, 'inventario', null, j.nosso); }
const FALA_TATICA = {
  junto: ['Do seu lado.', 'Juntos.'], frente: ['Eu vou na frente.', 'Fica atrás de mim.'], longe: ['De longe, então.', 'Daqui eu acerto.'],
  protege: ['Ninguém encosta em você.', 'Estou colado.'], recua: ['Fico fora disso.', 'Fico atrás.'],
};
function daOrdem(c, t) {
  const nao = podeTatica(c, t);
  if (nao) { som.nao(); aviso(nao, 2.5); return false; }
  c.tatica = t; armaPraTatica(c);
  balao(c, FALA_TATICA[t][R() * 2 | 0], 2, 0);
  return true;
}
const equipe = () => [...soltos(), ...(merc() ? [merc()] : [])];
function abreOrdens(sel = 0) {
  const l = equipe();
  if (!l.length) return BAS.pode() ? BAS.abre() : FOG.construir();
  const nomeC = c => c.nome.split(/[ ,]/)[0];
  abreMenu({ titulo: 'Ordens', sel, tipo: 'escolha', rodape: 'O mundo não para: dê a ordem rápido.', opcoes: [
    ...l.map(c => ({ txt: nomeC(c), info: TATICAS[c.tatica || 'junto'][0] + (c.modo === 'espera' ? ', esperando' : ''), f: () => ordensDe(c) })),
    l.length > 1 && { txt: 'Todos', info: 'a mesma ordem para todos', f: () => ordensDe(null) },
    { txt: G.juntos ? 'Cada um no seu passo' : 'Andar juntos', info: G.juntos ? 'agora: juntos' : '', desc: G.juntos ? 'Você anda no seu ritmo, e quem estiver pesado fica para trás.' : 'O grupo vai no passo de quem está mais lento, para ninguém ficar para trás.',
      f: () => { G.juntos = !G.juntos; const c = l[0]; balao(c, G.juntos ? 'Tá. No mesmo passo.' : 'Vai indo, então.', 1.8, 0); } },
    { txt: 'Construir', info: BAS.pode() ? 'no seu terreno' : 'fogueira, tenda, estaca', f: () => FOG.construir() },
    { txt: 'Fechar', f: () => {} },
  ].filter(Boolean) });
}
// a palavra da ordem ao lado da barra do companheiro (palavra, não número)
function taticaHud(c, y) {
  const t = c.tatica || 'junto'; if (t === 'junto') return;
  g.font = '600 11px "Alegreya Sans", sans-serif'; g.textAlign = 'left'; g.textBaseline = 'middle';
  g.fillStyle = HC.borda; g.fillText(TATICAS[t][0], 117, y + 10); g.fillStyle = '#e8d8b0'; g.fillText(TATICAS[t][0], 116, y + 9); g.textBaseline = 'alphabetic';
}

function ordensDe(c) {
  const l = c ? [c] : equipe(), quem = c ? c.nome.split(/[ ,]/)[0] : 'Todos', atual = c && (c.tatica || 'junto');
  abreMenu({ titulo: quem, tipo: 'escolha', opcoes: [
    ...Object.entries(TATICAS).map(([t, [nome, desc]]) => {
      const nao = l.every(x => podeTatica(x, t));
      return { txt: nome, info: t === atual ? 'agora' : '', desc, off: !!nao, porque: c ? podeTatica(c, t) : 'Ninguém pode fazer isso.', f: () => { for (const x of l) if (!podeTatica(x, t)) daOrdem(x, t); } };
    }),
    l.every(x => x.modo === 'espera') ? { txt: 'Vem comigo', desc: 'Volta a andar com você.', f: () => { for (const x of l) { x.modo = 'segue'; balao(x, 'Bora.', 1.6, 0); } } }
      : { txt: 'Espera aqui', desc: 'Fica parado onde está. Se alguém atacar, se defende.', f: () => { for (const x of l) { x.modo = 'espera'; balao(x, 'Tá. Não demora.', 1.6, 0); } } },
    ...(c ? subir(c) : []),
    c?.nosso && { txt: 'Abrir a mochila dele', desc: 'Passe o arco, as flechas e o que ele deve carregar.', f: () => mochilaDoJoca(c) },
    { txt: 'Voltar', f: () => abreOrdens() },
  ].filter(Boolean), aoVoltar: () => abreOrdens() });
}
// onde o companheiro fica quando anda com você, pela tática: na frente, colado, atrás ou bem atrás
function lugarNaFila(j) {
  const t = j.tatica || 'junto', s = Math.sin(eu.ang), c = Math.cos(eu.ang), lado = j?.nosso ? 1 : j === joca2 && merc() ? -2.4 : -1;   // cada um no seu canto
  if (t === 'frente') return [eu.x + s * 90 + c * 30 * lado, eu.y + c * 56];
  if (t === 'protege') return [eu.x - s * 40 + c * 46 * lado, eu.y - c * 26];
  if (t === 'longe' || t === 'recua') return [eu.x - s * 140 + c * 30 * lado, eu.y - c * 90];
  return [eu.x - s * 70 + c * 34 * lado, eu.y - c * 44];
}
// o companheiro: segue você na posição da tática, briga com quem a tática manda, se defende e às vezes rola
function passoAmigo(j, dt) {
  if (j.preso || j.foi) { j.anda = false; j.vx = j.vy = 0; return; }
  if (j.caido) {
    j.caidoT -= dt;
    if (j.caidoT <= 0 && ![...bandidos, ...ferasBravas()].some(b => !b.caido && b.ia === 'luta' && dist(b, j) < 500)) { Object.assign(j, { caido: false, vida: Math.max(0.35, j.vida), estado: 'livre', acao: null, st: {} }); aviso(oNome(j) + ' se levanta, ' + (j.ela ? 'zonza.' : 'zonzo.'), 2.5); }
    return;
  }
  if (j.leva) return;   // com você nas costas: quem guia é você (membros.js)
  if (j.nosso) { j.J.passa(dt); if (j.caido) return; }
  j.vidaMax = HAB.vidaDele(j);
  passoLutador(j, dt);
  if (j.caido) return;
  j.cd -= dt * (HAB.sabeDele(j, 'luta', 2) ? 1.35 : 1); j.ladoT -= dt;
  const t = j.tatica || 'junto', foge = COM.foge() && j.modo !== 'espera';   // foge: você está correndo do perigo, e ele vai junto
  armaPraTatica(j);
  let alvo = null, md = 1e9, mn = 1e9;
  const brigando = [...bandidos, ...ferasBravas()].filter(b => !b.caido && !b.oculto && !b.arena && b.ia === 'luta' && !!b.sub === !!j.sub);
  if (t !== 'recua' && !foge) for (const b of brigando) {
    const d = dist(b, j), de = dist(b, eu), raio = t === 'frente' ? 820 : t === 'longe' ? 900 : 560;
    if (d < 900 && COM.tapado(j, b)) continue;   // do outro lado do muro: primeiro dá a volta com você
    if (t === 'protege' ? de > 320 && b.alvoLuta !== eu : !(d < raio || de < raio)) continue;
    let nota = t === 'frente' || t === 'protege' ? de * 0.8 + d * 0.3 - (b.alvoLuta === eu ? 320 : 0) : d;
    if (t !== 'frente' && amigos().some(o => o !== j && o.alvoLuta === b)) nota += 180;   // espalha: cada um pega um
    if (nota < mn) { mn = nota; md = d; alvo = b; }
  }
  j.alvoLuta = alvo;
  if (foge) { j.plano = 0; j.buffer = null; }
  if (j.estado === 'golpe' && j.plano > 0 && !j.buffer) { j.buffer = 'golpe'; j.plano--; }
  if (j?.nosso && ['come', 'bebe', 'enfaixa'].includes(j.estado)) { if (alvo || foge) { j.estado = 'livre'; j.acao = null; } else { j.J.passoGesto(dt); move(j, dt); return; } }   // chegou perigo: larga o que estava fazendo
  if (j.estado !== 'livre') { miraNoGolpe(j, j.alvoLuta, dt); move(j, dt); return; }
  if (alvo && j.modo !== 'espera') brigaPasso(j, alvo, md, dt);
  else if (t === 'recua' && !foge && j.modo !== 'espera' && brigando.some(b => dist(b, eu) < 700)) {   // fora da briga: atrás de você, longe do perigo
    const p = brigando.reduce((a, b) => dist(b, eu) < dist(a, eu) ? b : a), dx = eu.x - p.x, dy = eu.y - p.y, dd = Math.hypot(dx, dy) || 1;
    const tx = eu.x + dx / dd * 170, ty = eu.y + dy / dd * 110, ex = tx - j.x, ey = ty - j.y, de = Math.hypot(ex, ey);
    anda(j, de > 20 ? ex / de * 200 : 0, de > 20 ? ey / de * 200 * 0.78 : 0, dt);
    const ameaca = brigando.find(b => dist(b, j) < 150);
    j.bloqueando = !!ameaca; if (ameaca) { j.ang = angDe(ameaca.x - j.x, ameaca.y - j.y); j.dir = dirDe(j.ang); }
  } else {
    j.bloqueando = false;
    if (foge) {   // fugindo: só rola para escapar do golpe que vem nele
      const b = brigando.find(o => o.estado === 'golpe' && o.alvoLuta === j && dist(o, j) < 170), d = Math.hypot(eu.x - j.x, eu.y - j.y) || 1;
      if (!b) j.reagiu = 0; else if (!j.reagiu) { j.reagiu = 1; if (R() < 0.75 && j.fol > 0.3) { comecaRola(j, (eu.x - j.x) / d, (eu.y - j.y) / d); move(j, dt); return; } }
    }
    if (j.modo === 'segue' && !foge && indoBeber(j, dt, 105 * COM.passo(j))) j.agachado = false;
    else if (j.modo === 'segue') {   // na posição da tática; corre para alcançar
      const recuo = j.nosso ? PRO.atras(j) : 0, [fx, fy] = lugarNaFila(j), [qx, qy] = COM.destino(j, recuo ? [fx - Math.sin(eu.ang) * recuo, fy - Math.cos(eu.ang) * recuo * 0.7] : [fx, fy]), [tx, ty] = COM.guia(j, qx, qy, dt);   // de cara fechada, anda mais atrás
      const dx = tx - j.x, dy = ty - j.y, dd = Math.hypot(dx, dy);
      const longe = dd > 240, correr = COM.corre(j, dt, longe || dd > 40 && (eu.correndo || foge));   // o mesmo passo e o mesmo fôlego que você
      const v = COM.passo(j) * (correr ? (longe ? 220 : 210) : dd <= 40 && !(j.guia && j.guia.p) ? 0 : eu.agachado && !longe ? (sabe('furtivo', 1) ? 64 : 44) : 98);
      j.agachado = eu.agachado && !longe && !MEMB.arrasta(eu); COM.reclama(j, dt);
      anda(j, v ? dx / dd * v : 0, v ? dy / dd * v * 0.78 : 0, dt);
      if (!v && recuo && PRO.deCostas(j)) { j.ang = angDe(j.x - eu.x, j.y - eu.y); j.dir = dirDe(j.ang); }
    } else anda(j, 0, 0, dt);
    if (!j?.nosso) j.vida = Math.min(1, j.vida + 0.006 * dt);
  }
  const x0 = j.x, y0 = j.y; move(j, dt); if (j.modo === 'segue' && !alvo) COM.andou(j, x0, y0, Math.hypot(j.vx, j.vy), dt);
}
// briga de quem está do seu lado (o Sarko e os guardas): chega perto, bloqueia, rola, golpeia e rodeia
// no começo do golpe (antes da parte que acerta) ainda dá para corrigir a mira, como os bandidos fazem
function miraNoGolpe(j, alvo, dt) {
  if (!alvo || !(j.estado === 'puxa' || j.estado === 'golpe' && j.acao.t < j.acao.dur * j.acao.g.ativo[0])) return;
  j.ang += clamp(difAng(j.ang, angDe(alvo.x - j.x, alvo.y - j.y)), -6 * dt, 6 * dt); j.dir = dirDe(j.ang);
}
function brigaPasso(j, alvo, md, dt) {
  {
    const d = md, ar = armaDe(j), bicho = !!alvo.fera, perto = bicho && (alvo.estado === 'morde' || alvo.estado === 'dano' || alvo.estado === 'atordoado'),
      longe = ar.alc * (bicho && !perto ? 0.62 : 0.92), ux = (alvo.x - j.x) / d, uy = (alvo.y - j.y) * 1.6 / d;
    const lerdo = j?.nosso || j.contratado ? COM.passo(j) : 1, ir = (fx, fy, v) => anda(j, fx * v * lerdo, fy / 1.6 * v * 0.78 * lerdo, dt, false);
    if (j.estilo === 'arco' && ar.classe === 'arco') {   // arqueiro: fica longe e atira
      j.bloqueando = false;
      if (d < 280) ir(-ux, -uy, 120);
      else if (d > 540) ir(ux, uy, 120);
      else { if (j.ladoT <= 0) { j.lado = -j.lado; j.ladoT = 1.5 + R() * 2; } ir(-uy * j.lado, ux * j.lado, 50); }
      if (j.cd <= 0 && d < 660 && comecaArco(j)) { j.puxarAte = (ar.puxa || 0.8) * (0.9 + R() * 0.35) + (ar.arma ? 0.4 : 0); j.cd = j.estado === 'arma' ? 0 : 1.6 + R() * 0.8 + (ar.id === 'arcoLongo' ? 0.7 : 0); }
      const aa = angDe(alvo.x - j.x, alvo.y - j.y); j.ang += clamp(difAng(j.ang, aa), -10 * dt, 10 * dt); j.dir = dirDe(j.ang);
      return;
    }
    const guarda = j.estilo === 'guarda' || j.tatica === 'frente' || j.tatica === 'protege', frente = j.tatica === 'frente';
    if (alvo.estado === 'golpe' && alvo.alvoLuta === j && alvo.acao.t < alvo.acao.dur * alvo.acao.g.ativo[0] && !j.reagiu && d < ar.alc + 90) {
      j.reagiu = 1;
      if (R() < (guarda ? 0.85 : 0.4) + (HAB.sabeDele(j, 'defesa', 1) ? 0.2 : 0)) j.blTempo = guarda ? 0.8 : 0.6; else if (R() < 0.5 && j.fol > 0.4) { comecaRola(j, -ux + entre(-0.5, 0.5), (-uy + entre(-0.5, 0.5)) / 1.6); move(j, dt); return; }
    }
    if (alvo.estado !== 'golpe') j.reagiu = 0;
    j.blTempo = Math.max(0, (j.blTempo || 0) - dt); j.bloqueando = j.blTempo > 0;
    if (j.estilo === 'lanca' && d < ar.alc * 0.5 && alvo.estado !== 'atordoado') ir(-ux, -uy, 130);   // a lança não gosta de briga colada
    else if (j.cd <= 0 && j.fol > 0.3) {
      if (d > longe) ir(ux, uy, 165);
      else if (Math.abs(difAng(j.ang, angDe(alvo.x - j.x, alvo.y - j.y))) > 0.5) anda(j, 0, 0, dt);   // vira primeiro, depois golpeia
      else { const forte = R() < (frente ? 0.3 : 0.2); comecaGolpe(j, forte ? 'forte' : 'leve', 0); j.plano = forte ? 0 : 1 + (R() * 2 | 0) + (HAB.sabeDele(j, 'luta', 1) ? 1 : 0); j.cd = (frente ? 0.7 : 0.9) + R() * (frente ? 0.7 : 1.0); }
    } else if (bicho) { anda(j, 0, 0, dt); j.blTempo = Math.max(j.blTempo, d < 200 ? 0.15 : 0); j.bloqueando = j.blTempo > 0; }   // bicho: firme, de guarda alta, esperando o bote
    else if (d < longe * 1.1) ir(-ux, -uy, 70);
    else if (d > longe * 2) ir(ux, uy, 150);
    else { if (j.ladoT <= 0) { j.lado = -j.lado; j.ladoT = 1 + R() * 2; } ir(-uy * j.lado, ux * j.lado, 60); }
    const aa = angDe(alvo.x - j.x, alvo.y - j.y); j.ang += clamp(difAng(j.ang, aa), -10 * dt, 10 * dt); j.dir = dirDe(j.ang);
  }
}
// ---------- os guardas: vigiam o posto e brigam com bandido ou bicho que chegue perto ----------
const RAIO_GUARDA = 560;
// v54: a patrulha da Ferrugem, que vai e volta na estrada perto do posto dela (estradas.js mexe no lugar de cada um)
const patrulhaF = ['lanca', 'espada'].map((arma, i) => npc('Patrulha da Ferrugem', 'andarilho', FE.x - 400 - i * 80, FE.y + 200, { usa: 'guarda', alcance: 110, roupa: ROUPA_FERRUGEM, n: 2 + i, guarda: true, vidaMax: 2.4, equilMax: 1.6, equil: 1.6, corpo: corpoDeGuarda(arma, 'capacete') }));
gente.push(...patrulhaF);
// as listas que todo mundo consulta são montadas uma vez por passo (NO_PASSO), e não uma vez por bandido; quem caiu ou sumiu no meio do passo sai na hora
const NO_PASSO = { n: 0, g: -1, guardas: [], f: -1, feras: [] };
const todosGuardas = () => { if (NO_PASSO.g !== NO_PASSO.n) { NO_PASSO.g = NO_PASSO.n; NO_PASSO.guardas = juntaGuardas(); } return NO_PASSO.guardas.slice(); };
const juntaGuardas = () => [...guardas, ...cidadaos.filter(c => c.id === 'guardaPF'), ...patrulhaF, ...EMB.patrulha.filter(g => !g.oculto), ...DON.guardas.filter(g => !g.oculto), ...BAS.guardas(), ...COMC.guardas(), ...FAC.guardas(), ...ESC.guardas(), ...bandidos.filter(b => protegido(b) && !b.oculto && !b.caido)];
// quem recebe um procurado: os da Ferrugem (no posto, na patrulha e nos lugares que ela tomou) e os do portal do Ponto Final
const recebedores = () => [...guardas, ...cidadaos.filter(c => c.id === 'guardaPF'), ...patrulhaF, ...DON.guardas.filter(g => g.nome === 'Guarda da Ferrugem')];
const guardasNaLuta = () => { todosGuardas(); return NO_PASSO.guardas.filter(gd => gd.alvoLuta && !gd.caido && !gd.oculto); };
function ameacaDoPosto(gd) {
  let alvo = null, md = RAIO_GUARDA;
  for (const o of [...bandidos, ...ferasBravas()]) {
    if (o.caido || o.oculto || o.arena || o.carregado || o.preso || o.dorme || o.grupo === 'escolta' || doPortao(o) || o.grupo === 'patrulha' && o.ia !== 'luta' || gd.fac && !o.fera && o.ia !== 'luta' && amistoso(o) || gd.esco && ESC.ignora(o)) continue;
    const d = Math.min(dist(o, gd), dist(o, gd.posto) * 1.1);
    if (d < md) { md = d; alvo = o; }
  }
  return alvo;
}
function passoGuarda(gd, dt) {
  if (!gd.posto) gd.posto = { x: gd.x, y: gd.y, ang: gd.ang };
  if (gd.caido) {   // o guarda caído levanta quando a briga acaba
    gd.caidoT -= dt;
    if (gd.caidoT <= 0 && !ameacaDoPosto(gd)) Object.assign(gd, { caido: false, vida: 0.5, estado: 'livre', acao: null, st: {}, ia: null });
    return;
  }
  if (Math.hypot(gd.x - eu.x, gd.y - eu.y) > 2600) { gd.alvoLuta = null; return; }   // longe: fica parado no posto
  passoLutador(gd, dt);
  if (gd.caido) return;
  gd.cd = (gd.cd || 0) - dt; gd.ladoT = (gd.ladoT || 0) - dt; gd.lado = gd.lado || 1;
  const alvo = ameacaDoPosto(gd);
  if (alvo && !gd.alvoLuta && naTela(gd)) balao(gd, alvo.fera ? 'Bicho! Pra trás!' : 'Alto lá!', 2, 0);
  gd.alvoLuta = alvo;
  if (gd.estado === 'golpe' && gd.plano > 0 && !gd.buffer) { gd.buffer = 'golpe'; gd.plano--; }
  if (gd.estado !== 'livre') { miraNoGolpe(gd, alvo, dt); move(gd, dt); return; }
  if (alvo) { gd.anda = true; brigaPasso(gd, alvo, dist(gd, alvo), dt); }
  else if (gd.fac) FAC.anda(gd, dt);
  else if (gd.esco) ESC.anda(gd, dt);
  else {   // sem perigo: volta para o posto e se cura devagar
    gd.bloqueando = false;
    const dx = gd.posto.x - gd.x, dy = gd.posto.y - gd.y, dd = Math.hypot(dx, dy);
    if (dd > 8) { const v = gd.ritmo ? Math.min(125, dd * gd.ritmo) : 110; anda(gd, dx / dd * v, dy / dd * v * 0.78, dt); }
    else { anda(gd, 0, 0, dt); gd.anda = false; }
    gd.vida = Math.min(1, gd.vida + 0.01 * dt);
  }
  move(gd, dt);
}
// o bandido briga com quem estiver mais perto: você ou o Sarko
// bandido do bando (não as Correntes, nem procurado) deixa passar quem é conhecido entre eles
// o Sarko fugiu das Correntes: quem anda com ele à vista da patrulha vira caça também. Esperando longe, ninguém o vê
const comEscamado = b => !joca.preso && !joca.caido && !joca.oculto && !!joca.sub === !!b.sub && dist(joca, b) < 640 && dist(joca, eu) < 1100;
function amistoso(b) {
  if (b.grupo === 'escolta' || b.cobra) return !b.irritado;   // cobra: gente da Lua atrás de uma dívida
  if (EMB.tira(b)) return EMB.deles(b);
  if (CIN.tira(b)) return CIN.deles(b);
  if (ARC.tira(b)) return ARC.deles(b);
  if (VER.tira(b)) return VER.deles(b);
  if (VPE.tira(b)) return VPE.deles(b);
  if (VID.tira(b)) return VID.deles(b);
  if (b.grupo === 'patrulha') return !b.irritado && eu.raca !== 'escamado' && G.fama('fendas') < 0.75 && !comEscamado(b);   // caçam Escamados, e quem anda demais com eles
  return G.fama('bandidos') >= 0.15 && !b.grupo && !b.cacado && !b.procurado && !b.reforco && !b.irritado;
}
// v47: quem chama a briga (linha de frente, a Brita) atrai os golpes; quem fica de longe ou fora, menos. E três em cima
// de um só não acontece fácil: quem já tem gente batendo vale menos.
function pesoAlvo(o, quem) {
  const t = o.tatica, k = t === 'frente' || o.estilo === 'guarda' ? 0.65 : t === 'recua' ? 1.8 : t === 'longe' ? 1.25 : 1;
  const n = [...bandidos, ...FERAS].filter(x => x !== quem && !x.caido && x.alvoLuta === o).length;
  return k * (1 + 0.3 * Math.max(0, n - 1));
}
function escolheAlvo(b) {
  if (b.arena) return b.arena.caido || b.arena.oculto ? null : b.arena;
  let m = null, md = 1e9;
  for (const o of [eu, ...amigos(), ...guardasNaLuta().filter(gd => gd.alvoLuta === b)]) if (!o.caido && !(o === eu && (G.evento || DES.preso()))) { const d = dist(b, o) * (o === eu ? 0.9 : 1) * pesoAlvo(o, b); if (d < md) { md = d; m = o; } }
  return m;
}
// a caçada cansa: quem corre atrás de alguém que foge vai perdendo o passo e uma hora larga. Quem veio atrás de você de
// propósito (o rival, a cobrança, o alarme do Forte e da Arca, um chefe) aguenta mais
const FOLEGO_CACA = 9;
const folegoDeCaca = b => b.papel === 'marcado' || b.papel === 'comparsa' || b.cobra ? 18 : b.chefe ? 16 : doPortao(b) || b.reforco ? 13 : FOLEGO_CACA;
function cacada(b, al, d, alc, dt) {   // devolve true quando ele desiste
  const v = Math.hypot(al.vx, al.vy), some = v > 60 && (al.vx * (al.x - b.x) + al.vy * (al.y - b.y)) / (v * (d || 1)) > 0.25;
  b.cacou = some ? (b.cacou || 0) + dt : Math.max(0, (b.cacou || 0) - dt * (d < alc * 1.6 ? 1 : 0.25));
  return b.cacou > folegoDeCaca(b) && d > 140;
}
function largaCaca(b) {
  b.ia = 'volta'; b.alvoLuta = null; b.cansou = G.t + 14; b.raiva = 0; b.cacou = 0; b.bloqueando = false;
  if (!b.fera && naTela(b) && G.t > (G.largou || 0)) { G.largou = G.t + 8; balao(b, ['Deixa... deixa ir.', 'Corre, covarde!', 'Não vale o suor.', 'Da próxima não escapa.'][R() * 4 | 0], 2.2, 0); }
}
// a guarda da cidade e dos postos: chefe nenhum briga na porta deles
const comGuarda = p => todosGuardas().some(gd => !gd.inimigo && !gd.oculto && !gd.caido && !!gd.sub === !!p.sub && dist(gd, p) < 950);
// o alvo se distraiu: enfaixando, comendo, cavando, sem fôlego ou zonzo. Quem tem manha não espera
const DISTRAI = new Set(['enfaixa', 'come', 'bebe', 'cata', 'abre', 'minera', 'furta', 'assa', 'faz', 'atordoado']);
const aberturaDe = o => DISTRAI.has(o.estado) || o.fol < 0.12;
// quem mais está em cima do mesmo alvo: quantos golpeiam agora, e o mais perto de b (para fechar pelo outro lado)
function cerco(b, al) {
  let bate = 0, junto = null, md = 520, puxa = false;
  for (const o of bandidos) { if (o === b || o.caido || o.oculto || o.alvoLuta !== al || o.ia !== 'luta') continue;
    if (o.estado === 'golpe') { bate++; if (o.acao.t < 0.12) puxa = true; }
    const d = dist(o, b); if (d < md && armaDe(o).classe !== 'arco') { md = d; junto = o; } }
  return { bate, junto, puxa };
}
// o vigia: anda em volta do acampamento, olha para fora, não dorme e vê longe. Assobia uma vez e acorda todo mundo
const VIGIAS = [[-430, 40], [-170, 330], [260, 320], [450, 20], [130, -330], [-280, -260]];
function rondaDoVigia(b, vai, dt) {
  if (b.achou !== G.dia && dist(b, eu) < 1600) { const c = bandidos.find(o => o !== b && o.caido && !o.oculto && !o.cativo && !o.sub && o.acordaEm !== undefined && dist(o, b) < 270); if (c) { b.achou = G.dia; b.ang = angDe(c.x - b.x, c.y - b.y); assobia(b); } }   // achou alguém no chão
  const i = b.posto0 || 0, [dx, dy] = VIGIAS[i % VIGIAS.length], q = { x: AC.x + dx, y: AC.y + dy };
  if (vai(q, 55)) { b.espera -= dt; b.olho = (b.olho || 0) + dt; b.ang = angDe(dx, dy) + Math.sin(b.olho * 0.7) * 0.9; b.dir = dirDe(b.ang); if (b.espera <= 0) { b.posto0 = i + 1; b.espera = 7 + R() * 6; } }
}
// quem apanha dormindo faz barulho: os de perto acordam, cada um no seu tempo. Cair de uma vez só faz menos barulho
function barulhoDoGolpe(o, raio) {
  let n = 0;
  for (const b of bandidos) if (b !== o && !b.caido && !b.oculto && !b.apagado && !b.rendido && !b.ajuda && !!b.sub === !!o.sub && b.ia !== 'luta' && b.ia !== 'foge' && !b.medo && dist(b, o) < raio && !amistoso(b) && !protegido(b)) {
    b.pronto = G.t + (b.dorme ? 1 : 0.2) + n++ * 0.5; b.dorme = false; b.acordado = true; b.ia = 'luta'; b.viu = 1.2; if (n === 1) balao(b, 'Que foi isso?', 1.4, 0);
  }
}
function assobia(b) {
  som.assobio(); balao(b, 'GENTE! DE PÉ!', 2.2, 0); let n = 0;
  for (const o of bandidos) if (o !== b && !o.caido && !o.oculto && (o.n < 4 || o.acamp || o.papel === 'herdeiro') && dist(o, b) < 1500 && o.ia !== 'luta') { o.pronto = G.t + (o.dorme ? 2.5 : 0.8) + (o.chefe ? 9 : n++ * 1.8) + R(); o.dorme = false; o.acordado = true; o.ia = 'luta'; o.viu = 1.2; }   // cada um levanta, pega a arma e vem; o Brasa por último
}
function passoBandido(b, dt) {
  if (b.caido || b.oculto || protegido(b)) return;
  passoLutador(b, dt);
  if (b.caido || UTI.fora(b, dt) || COB.cuida(b, dt) || VID.cuida(b, dt)) return;
  if (b.rendido) return RIV.rendido(b, dt);
  if (b.ajuda) return RIV.ajudando(b, dt);
  if (RESP.cuida(b, dt)) return;   // olhou duas vezes, e não vem
  b.cd -= dt; b.viu = Math.max(0, b.viu - dt); b.ladoT -= dt;
  const d = dist(b, eu), noite = escuridao() > 0.55, ar = armaDe(b);
  const vai = (alvo, vel) => {
    const dx = alvo.x - b.x, dy = alvo.y - b.y, dd = Math.hypot(dx, dy);
    if (dd < 8) { anda(b, 0, 0, dt); return true; }
    anda(b, dx / dd * vel, dy / dd * vel * 0.78, dt); return false;
  };
  if (b.dorme && (hora() >= 5 || b.ia === 'luta')) b.dorme = false;
  if (hora() >= 5 && hora() < 6) b.acordado = false;
  if (b.fraco && b.vida >= 0.45) b.fraco = false;   // quem fugiu quase morto só compra briga de novo depois de se refazer
  if (b.ia !== 'luta' && b.ia !== 'foge' && !b.fraco && !eu.caido && !G.evento && !(eu.furtivo > 0)) {
    let visao = b.dorme ? (eu.correndo && !sabe('furtivo', 2) ? (UTI.pisaLeve() ? 125 : 250) : 0) : noite ? 250 : 470;
    if (b.vigia) visao = noite ? 430 : 640;
    if (b.cansou > G.t && (d > 190 || Math.min(Math.hypot(b.x - b.casa.x, b.y - b.casa.y), Math.hypot(eu.x - b.casa.x, eu.y - b.casa.y)) > 1500)) visao = 0;   // o chefe que acabou de largar a briga não volta atrás
    if (eu.agachado) visao *= 0.5 * (1 - tk('furtivo') * 0.012);
    if (eu.corpo.lampiaoAceso && escuridao() > 0.3) visao *= 2;
    visao *= visTorm() * SOLO.visto();   // quem anda só chama menos atenção
    if (eu.correndo) visao *= UTI.pisaLeve() ? 1.12 : 1.25;
    if (eu.anda && !eu.agachado) visao *= 1 + (MEMB.range(eu) - 1) * 0.5;   // a perna de sucata range; a da Arca não faz barulho
    const ouve = eu.agachado || UTI.mudo() ? 55 : 150;   // de costas para você, é o ouvido que acusa
    const olha = ((eu.x - b.x) * Math.sin(b.ang) + (eu.y - b.y) * 1.6 * Math.cos(b.ang)) / Math.max(d, 1);
    if (d < visao && (b.dorme || olha > -0.2 || d < ouve) && amistoso(b)) {
      if (b.grupo !== 'pedagio' && !doPortao(b) && !b.cobra && G.t > (b.saudou || 0)) { b.saudou = G.t + 45; balao(b, b.grupo === 'patrulha' ? ['Viu algum Escamado por aí? A Arca paga.', raca().maquina ? 'Circula, lata. Isso não é com você.' : 'Circula. Isso não é com você.', 'Correntes. Sai da estrada.'][b.n % 3] : G.rep.bandidos >= 0.45 ? ['Ô, parceiro! Senta aí no fogo.', 'A Lua mandou dizer que você é dos nossos.'][b.n % 2] : ['Passa, conhecido. Devagar.', 'A proteção tá paga. Segue.'][b.n % 2], 2.8, 0); }
    } else if (d < visao && (b.dorme || olha > -0.2 || d < ouve)) {
      if (b.dorme) { b.dorme = false; b.acordado = true; }
      b.ia = 'luta'; b.viu = 1.4; som.alerta(); if (b.vigia && !(b.calado > G.t)) assobia(b); b.leu = 0;
      if (!(b.calado > G.t)) for (const o of bandidos) if (o !== b && !o.caido && !(o.cansou > G.t) && dist(o, b) < 700 && o.ia !== 'luta' && !o.medo && !amistoso(o)) { o.ia = 'luta'; o.viu = 1.4; }
    }
  }
  // um guarda partiu para cima: o bandido revida
  if (b.ia !== 'luta' && b.ia !== 'foge' && !b.fraco && guardasNaLuta().some(gd => gd.alvoLuta === b && dist(gd, b) < 320)) { b.dorme = false; b.ia = 'luta'; b.viu = 1.4; }
  b.alvoLuta = b.ia === 'luta' ? escolheAlvo(b) : null;
  if (b.grupo === 'patrulha' && b.ia === 'luta' && b.viu > 1.3 && comEscamado(b) && G.t > (b.saudou || 0)) { b.saudou = G.t + 45; balao(b, ['Esse chifrudo tem dono! Larga ele!', 'Olha a mercadoria fugida ali!', 'O escamado vivo. O outro, tanto faz.'][b.n % 3], 2.8, 0); }
  if (b.ia === 'luta' && b.viu > 1.3) joca_diz('luta', 0.5);
  if (b.chefe && b.ia === 'luta' && !b.apresentou) { b.apresentou = true; const C = CHEFES[b.boss] || CHEFES.brasa; cartaz(C[0], C[1], urlRetrato(C[2])); }
  if (b.furia && R() < dt * 18 && naTela(b)) G.poeira.push({ x: b.x + Math.sin(b.ang) * 26 + entre(-8, 8), y: b.y - entre(70, 120), vx: entre(-12, 12), vy: entre(-70, -30), t: 0, v: entre(0.25, 0.5), tam: 3, c: [240, 138, 42] });
  if (b.ia === 'luta') {
    const al = b.alvoLuta;
    const bravo = G.t < (b.raiva || 0);   // apanhou há pouco: persegue mais longe
    if (!al || G.evento || Math.hypot(al.x - b.casa.x, al.y - b.casa.y) > (bravo ? 3200 : 2200) && dist(b, al) > (b.cacou > 3 && folegoDeCaca(b) === FOLEGO_CACA ? 320 : 700)) { b.ia = 'volta'; b.alvoLuta = null; move(b, dt); return; }
    if (b.boss === 'brasa' && b.estado === 'livre' && (Math.hypot(b.x - b.casa.x, b.y - b.casa.y) > 1750 || !al.guarda && (Math.hypot(al.x - b.casa.x, al.y - b.casa.y) > 1750 || comGuarda(al) || comGuarda(b)))) {   // o Brasa não briga longe do que é dele, nem na porta dos guardas
      const ja = b.cansou > G.t; b.ia = 'volta'; b.cansou = G.t + 14; b.raiva = 0; b.alvoLuta = null; if (naTela(b) && !ja) balao(b, comGuarda(al) ? 'Se esconde atrás deles, vai. Eu sei esperar.' : 'Já correu demais. Na minha casa a gente termina.', 3.4, 0);
      for (const o of bandidos) if (o !== b && !o.caido && o.ia === 'luta' && (o.n < 4 || o.acamp)) { o.ia = 'volta'; o.cansou = G.t + 14; o.raiva = 0; o.alvoLuta = null; }
      move(b, dt); return;
    }
    const d = Math.max(dist(b, al), 0.01);
    if (b.papel === 'marcado') { if (b.vida < 0.26 && RIV.perdendo(b)) return; }
    else if (b.vida < 0.2 && !b.chefe && !b.arena && b.grupo !== 'cascos' && !doPortao(b)) { b.ia = 'foge'; if (b.fraco) return; b.fraco = true; DON.fugiu(b); aviso(b.papel ? b.nome.replace('bandido', 'O bandido') + ' foge mancando.' : 'O bandido foge mancando.', 2); return; }
    if (!b.arena && cacada(b, al, d, ar.alc, dt) && b.estado === 'livre') { largaCaca(b); move(b, dt); return; }
    const folego = b.cacou > folegoDeCaca(b) * 0.55 ? 0.68 : 1;   // já vem ofegando
    const alvoAng = angDe(al.x - b.x, al.y - b.y);
    if (b.pronto > G.t && d > 230 && b.estado === 'livre') { anda(b, 0, 0, dt); b.ang += clamp(difAng(b.ang, alvoAng), -5 * dt, 5 * dt); b.dir = dirDe(b.ang); move(b, dt); return; }   // ainda pegando a arma
    if (b.estado !== 'livre') {
      if (b.estado === 'puxa' || b.estado === 'golpe' && b.acao.t < b.acao.dur * b.acao.g.ativo[0]) { b.ang += clamp(difAng(b.ang, alvoAng), -5 * dt, 5 * dt); b.dir = dirDe(b.ang); }
      move(b, dt); return;
    }
    // reações ao golpe do jogador: bloqueia ou rola para longe
    if (al.estado === 'golpe' && al.acao.t < 0.06 && d < armaDe(al).alc + 70 && !b.reagiu) {
      b.reagiu = 1;
      const r = R(), M = b.manha || 0, forte = al.acao.tipo !== 'leve', df = (DEFENDE[M] * (b.jeito ? b.jeito.df : 1) + (b.leu || 0)) * (forte ? 0.7 : 1) * (b.boss === 'brasa' ? 0.75 : 1);   // do golpe forte se rola; do leve se defende
      if (r < df && ar.classe !== 'arco') b.blTempo = 0.5 + R() * 0.4;
      else if (r < df + ROLA[M] * (b.jeito ? b.jeito.rola : 1) * (forte ? 1.7 : 1) && b.fol > 0.35 && b.boss !== 'brasa') { const ux = (b.x - al.x) / d, uy = (b.y - al.y) * 1.6 / d; comecaRola(b, ux + entre(-0.6, 0.6), (uy + entre(-0.6, 0.6)) / 1.6); move(b, dt); return; }
    }
    if (al.estado !== 'golpe') b.reagiu = 0;
    b.blTempo = Math.max(0, (b.blTempo || 0) - dt);
    b.bloqueando = b.blTempo > 0;
    if (!b.sub && !b.arena && d > 70 && d < 2400) {   // parede no meio: dá a volta pela esquina ou pelo portão; sem caminho, desiste
      const q = COM.guia(b, al.x, al.y, dt, al), volta = b.guia && b.guia.p;
      b.semCaminho = volta || !b.guia.fechado ? 0 : (b.semCaminho || 0) + dt;
      if (b.semCaminho > 5) { b.semCaminho = 0; largaCaca(b); move(b, dt); return; }
      if (volta) { const qx = q[0] - b.x, qy = q[1] - b.y, qd = Math.hypot(qx, qy) || 1, v = 190 * folego; b.blTempo = 0; b.bloqueando = false; anda(b, qx / qd * v, qy / qd * v * 0.78, dt); move(b, dt); return; }
    }
    const ux = (al.x - b.x) / d, uy = (al.y - b.y) * 1.6 / d;   // para onde está o alvo (no chão achatado)
    const jt = b.jeito ? b.jeito.vel : 1, ir = (fx, fy, v) => anda(b, fx * v * jt, fy / 1.6 * v * jt * 0.78, dt, false);
    if (ar.classe === 'arco') {   // atirador: mantém distância e atira
      const T = ar.id === 'arcoLongo' ? [360, 700, 860] : ar.id === 'besta' ? [230, 480, 640] : [260, 520, 640];
      if (d < T[0]) ir(-ux, -uy, 95);
      else if (d > T[1]) ir(ux, uy, 85);
      else ir(-uy * b.lado, ux * b.lado, 50);
      if (b.ladoT <= 0) { b.lado = -b.lado; b.ladoT = 1.5 + R() * 2; }
      if (b.cd <= 0 && d < T[2]) { comecaArco(b); b.puxarAte = ar.arma ? 0.75 + R() * 0.3 : (ar.puxa || 0.8) * (0.94 + R() * 0.38); b.cd = b.estado === 'arma' ? 0.3 : 1.8 + R() * 0.9 + (ar.id === 'arcoLongo' ? 0.8 : 0); }
    } else {
      if (b.investe > G.t && d > ar.alc) { b.blTempo = 0.12; b.bloqueando = true; ir(ux, uy, 400); b.ang += clamp(difAng(b.ang, alvoAng), -8 * dt, 8 * dt); b.dir = dirDe(b.ang); move(b, dt); return; }
      const deLonge = al === eu && d > 240 && armaDe(eu)?.classe === 'arco' ? 1 + 0.07 * (1 + (b.manha || 0)) : 1;   // contra arco ninguém vem passeando
      const longe = ar.alc * 0.8, M = b.manha || 0, aberto = aberturaDe(al), W = cerco(b, al);
      if (b.ladoT <= 0) {   // rodeia para o lado em que o companheiro não está: fecha o cerco
        const j = W.junto; b.lado = j && M ? ((j.x - al.x) * (b.y - al.y) - (j.y - al.y) * (b.x - al.x) > 0 ? -1 : 1) : R() < 0.5 ? -1 : 1; b.ladoT = 0.8 + R() * 1.4;
      }
      if (aberto && d < 620) b.cd -= dt * AFOITO[M];
      if (W.puxa && !b.entrou) { b.entrou = 1; if (M && d < longe * 2.4 && R() < 0.2 + M * 0.15) b.cd = Math.min(b.cd, 0.12 + R() * 0.2); }   // um puxou o golpe: outro entra junto, pelo lado
      if (!W.puxa) b.entrou = 0;
      const cheio = W.bate >= (M >= 2 ? 2 : 1) + (aberto ? 1 : 0) && b.cd > -1.2;   // não se atropelam: quem sobra fecha a saída e espera
      if (b.cd <= 0 && b.fol > 0.3 && !cheio) {   // hora de atacar: chega perto e golpeia
        if (d > longe) {   // às vezes vem correndo e já entra com o golpe de corrida
          if (ar.classe !== 'arco' && d > longe * 1.6 && d < longe * 2.6 && b.fol > 0.5 && R() < 0.02) { comecaGolpe(b, 'corrida', 0); b.cd = 1.6 + R(); }
          else ir(ux, uy, (aberto ? 205 : 185) * folego * deLonge);
        }
        else {
          const forte = R() < (b.chefe ? 0.4 : aberto ? 0.45 : 0.25);
          b.plano = forte ? 0 : Math.floor(R() * (b.chefe ? 3 : 2 + M * 0.3)) + (b.jeito ? b.jeito.combo : 0);
          comecaGolpe(b, forte ? 'forte' : 'leve', 0);
          if (forte) b.segurarAte = R() < 0.4 ? 0.6 : 0;
          b.cd = (RITMO[M] + R() * 1.1) * (b.jeito ? b.jeito.ritmo : 1) * (b.furia ? (b.boss === 'capataz' ? 0.65 : 0.8) : 1);
        }
      } else if (d > longe * 2) ir(ux, uy, d > 320 || deLonge > 1 ? 190 * folego * deLonge : 95);
      else if (d < longe * 1.1) ir(-ux, -uy, 75);
      else ir(-uy * b.lado, ux * b.lado, 62);   // rodeia, esperando a hora
    }
    b.ang += clamp(difAng(b.ang, alvoAng), -8 * dt, 8 * dt); b.dir = dirDe(b.ang);
  } else if (b.ia === 'foge' || b.ia === 'volta') {
    b.bloqueando = false;
    if (b.boss === 'brasa') { b.vida = Math.min(1, b.vida + 0.05 * dt); if (b.vida >= 1) { b.mereceu = null; if (b.furia) { b.furia = false; if (b.corpo.eq.arma1) b.corpo.eq.arma1.ef = null; } } }   // em casa ele se refaz: não dá para cansar o Brasa aos pouquinhos
    if (b.fraco && !eu.caido && d < 380) { b.ia = 'foge'; vai({ x: b.x + (b.x - eu.x) / Math.max(d, 1) * 200, y: b.y + (b.y - eu.y) / Math.max(d, 1) * 200 }, 140); }   // com você perto, corre para o outro lado
    else if (vai(b.casa, b.ia === 'foge' ? 140 : b.cansou > G.t - 30 ? 125 : 80)) { b.ia = 'ronda'; b.leu = 0; }
  } else {   // ronda de dia, perto da fogueira à noite; sara devagar em casa
    b.vida = Math.min(1, b.vida + 0.01 * dt); b.bloqueando = false;
    const fogo = fogoDe(b), lugarFogo = lugarFogoDe(b);
    if (b.vigia) rondaDoVigia(b, vai, dt);
    else if (noite) {
      if (vai(lugarFogo, 60)) { b.ang = angDe(fogo.x - b.x, fogo.y - b.y); b.dir = dirDe(b.ang); if (hora() < 5 && !b.acordado && b.grupo !== 'cascos') b.dorme = true; }
      if (b.dorme && naTela(b) && R() < dt * 0.8) G.zzz.push({ x: b.x + 10, y: b.y - 120, t: 0 });   // ronco
    }
    else {
      b.espera -= dt;
      if (!b.alvo || b.espera <= 0) { const a = R() * 6.28, rr = R() * 260; b.alvo = { x: b.casa.x + Math.cos(a) * rr, y: b.casa.y + Math.sin(a) * rr * 0.6 }; b.espera = 4 + R() * 4; }
      const persegue = b.grupo === 'estrada' || b.grupo === 'pedagio' && EMB.est() === 'chama' || b.papel === 'marcado' || b.papel === 'comparsa' || b.papel === 'comboio' || b.papel === 'carro';   // v55: quem volta atrás de você também vem depressa
      if (vai(b.alvo, persegue ? 125 : 50) && !persegue) b.alvo = null;
    }
  }
  // combo de mais golpes: guarda o próximo
  if (b.estado === 'golpe' && b.plano > 0 && !b.buffer) { b.buffer = 'golpe'; b.plano--; }
  move(b, dt);
}

// ---------- flechas ----------
// a que errou sempre fica na areia, num lugar aonde dá para chegar: dentro de parede ou pedra, volta um pouco pelo caminho
function ondeCai(f) {
  const v = Math.hypot(f.vx, f.vy) || 1, p = { x: clamp(f.x, 80, MW - 80), y: clamp(f.y, 80, MH - 80), raio: 10, vx: 0, vy: 0, sub: f.dono.sub };
  for (let i = 0; i < 60; i++) { const q = { ...p }; empurra(q, M.coisas, []); if (Math.hypot(q.x - p.x, q.y - p.y) < 3) break; p.x -= f.vx / v * 18; p.y -= f.vy / v * 18; }
  return { x: p.x, y: p.y };
}
// v85: o que cada arco de bioma tem de seu (só na sua mão e na de quem anda com você)
function jeitoDoArco(f, o) {
  const a = f.ar; if (!a) return 1; const d = Math.hypot(o.x - f.x0, (o.y - f.y0) * 1.6);
  return (a.perto && d < 260 ? a.perto : 1) * (a.longe ? 1 + a.longe * clamp((d - 250) / 550, 0, 1) : 1) * (a.manso && f.calmo && o.ia !== 'foge' ? a.manso : 1);
}
function passoFlechas(dt) {
  for (const f of G.flechas) {
    const fx = f.x, fy = f.y; f.x += f.vx * dt; f.y += f.vy * dt; f.vida -= dt;
    if (!f.dono.sub && COM.parede(fx, fy, f.x, f.y)) { f.x = fx; f.y = fy; f.vida = -1; if (naTela(f)) { som.em(f.x).bloqueio(0.15); faisca(f.x, f.y - 70, '#d8c49a', 4); } }   // casa, muro e ônibus param a flecha
    const alvos = f.dono.inimigo ? [eu, ...amigos(), ...guardasNaLuta()] : [...bandidos.filter(b => f.dono === eu || !protegido(b)), ...ferasBravas()];
    for (const o of alvos) {
      if (o.caido || f.vida <= 0) continue;
      if (Math.hypot(o.x - f.x, (o.y - f.y) * 1.6) < 26) {
        const d = Math.hypot(f.vx, f.vy * 1.6);
        if (f.tiro) { f.vida = -1; f.acertou = 1; UTI.acertou(f, o, f.vx / d, f.vy * 1.6 / d); continue; }
        if (f.dono === eu && o.inimigo) treina('arco', 0.06 * HAB.aula(o));
        recebe(o, f.dono, f.dano * jeitoDoArco(f, o) * (f.dono === eu ? 1 + tk('arco') * 0.015 + (sabe('arco', 3) ? 0.12 : 0) : 1), false, { classe: 'arco', eq: f.eq, ef: f.ef, fura: f.fura < 1 ? f.fura : 0, rompe: f.rompe }, f.vx / d, f.vy * 1.6 / d, true);
        f.vida = -1; f.acertou = 1;
        if (f.dono === eu && FLECHAS[f.mun] && !FLECHAS[f.mun].queima && R() < 0.65) (o.cravadas = o.cravadas || {})[f.mun] = (o.cravadas[f.mun] || 0) + 1;   // a flecha fica cravada e cai junto quando ele cai
      }
    }
    if (!f.dono.inimigo) for (const c of CALANGOS) if (c.vivo && f.vida > 0 && Math.hypot(c.x - f.x, (c.y - f.y) * 1.6) < 18 && f.tiro !== 'boleadeira') { matouCalango(c, f.vx / 600, f.vy / 600); f.vida = -1; f.acertou = 1; }
    if (f.vida <= 0 && f.tiro) { UTI.caiuTiro(f); continue; }
    if (f.vida <= 0 && !f.acertou && (f.dono === eu || f.dono?.nosso)) { const p = ondeCai(f); if (!FLECHAS[f.mun].queima) largaChao(f.mun, 1, null, p.x, p.y); else if (f.fogo) for (let i = 0; i < 10; i++) G.poeira.push({ x: p.x + entre(-8, 8), y: p.y - entre(0, 10), vx: entre(-12, 12), vy: entre(-50, -20), t: 0, v: entre(0.4, 0.9), tam: 3, c: COR_EF.fogo }); }
  }
  G.flechas = G.flechas.filter(f => f.vida > 0);
}

// ---------- calangos: lagartos que correm em rajadas, fogem de quem chega perto e viram comida ----------
const CALANGOS = [];
function espalhaCalangos() {
  CALANGOS.length = 0;
  let t = 0;
  while (CALANGOS.length < 14 && t++ < 2000) {
    const x = entre(150, VW0 - 150), y = entre(260, VH0 - 100);
    if (Object.values(LUGAR).some(l => Math.hypot(l.x - x, l.y - y) < 420) || dentroTunel(x, y, 120) || M.coisas.some(c => c.raio && Math.hypot(c.x - x, c.y - y) < c.raio + 40)) continue;
    CALANGOS.push({ x, y, casa: { x, y }, ang: R() * 6.28, dir: 0, vx: 0, vy: 0, ph: 0, vivo: true, t: R() * 3, corre: 0, susto: 0 });
  }
  for (let i = 0; i < 10; i++) CALANGOS.push({ x: -900, y: -900, casa: { x: -900, y: -900 }, solto: true, ang: 0, dir: 0, vx: 0, vy: 0, ph: 0, vivo: true, t: R() * 3, corre: 0, susto: 0 });
}
// v56: o mapa é grande demais para encher de calango. Dez deles moram onde você estiver.
let calT = 0;
function mudaCalangos(dt) {
  if ((calT -= dt) > 0 || eu.sub) return; calT = 1.5;
  const c = CALANGOS.find(c => c.solto && c.vivo && dist(c, eu) > 3000); if (!c) return;
  const p = lugarAberto(eu, 1000, 2400); if (p && !naTela(p)) Object.assign(c, { x: p.x, y: p.y, casa: { x: p.x, y: p.y }, vx: 0, vy: 0, corre: 0 });
}
function passoCalangos(dt) {
  mudaCalangos(dt);
  for (const c of CALANGOS) {
    if (!c.vivo) continue;
    const d = Math.hypot(eu.x - c.x, (eu.y - c.y) * 1.4);
    const alerta = eu.correndo ? 280 : eu.agachado ? 70 : 165;
    c.t -= dt; c.corre -= dt;
    if (d < alerta && c.susto <= 0) {   // susto: dispara para longe de você
      const a = angDe(c.x - eu.x, c.y - eu.y) + entre(-0.6, 0.6);
      c.ang = a; c.corre = entre(0.45, 0.8); c.susto = entre(0.9, 1.6); c.vel = entre(240, 300);
    }
    c.susto -= dt;
    if (c.corre <= 0 && c.t <= 0) {   // à toa: anda um pouco e para
      c.t = entre(2, 6);
      if (R() < 0.7) { const vc = Math.hypot(c.casa.x - c.x, c.casa.y - c.y); c.ang = vc > 260 ? angDe(c.casa.x - c.x, c.casa.y - c.y) : R() * 6.28; c.corre = entre(0.25, 0.6); c.vel = entre(120, 190); }
    }
    const v = c.corre > 0 ? c.vel : 0;
    c.vx = Math.sin(c.ang) * v; c.vy = Math.cos(c.ang) * v * 0.78;
    c.x = clamp(c.x + c.vx * dt, 60, MW - 60); c.y = clamp(c.y + c.vy * dt, 200, MH - 40);
    c.dir = dirDe(c.ang);
    if (v) c.ph += dt * v / 22;
    if (v > 200 && R() < dt * 20 && naTela(c)) G.poeira.push({ x: c.x + entre(-6, 6), y: c.y, vx: -c.vx * 0.2, vy: entre(-20, -5), t: 0, v: 0.4, tam: 1, c: AREIA[3] });
  }
}
function matouCalango(c, ux, uy) {
  aprende('calango');
  joca_diz('calango', 0.5);
  c.vivo = false; som.em(c.x).acerto(0.1, true);
  for (let i = 0; i < 8; i++) G.poeira.push({ x: c.x, y: c.y - 6, vx: ux * entre(30, 110) + entre(-30, 30), vy: entre(-110, -30), t: 0, v: 1, tam: 1 + (R() * 2 | 0), c: [150, 30, 24], cai: true, chao: c.y + entre(-4, 6) });
  largaChao('carneCrua', 1, null, c.x, c.y);
  if (!G.avisou.calango) { G.avisou.calango = 1; aviso('Carne de calango. Crua vira a barriga; a Dona Celeste assa, e a fogueira do acampamento também.', 4); }
}
function desenhaCalango(c) {
  const F = FOLHA.calango, q = c.corre > 0 ? 'corre' + (1 + Math.floor(c.ph) % 4) : 'parado', A = ARTE.pede('calango', performance.now() / 1000);
  sombra(c.x, c.y + 1, 14, 4);
  const k = A && ARTE.quadro(A, c.corre > 0 ? 'corre' + (1 + Math.floor(c.ph * 2) % 8) : 'parado', c.dir);
  if (k) { ARTE.desenha(g, A, k, Math.round(c.x), Math.round(c.y)); return; }
  if (!A && !ARTE.falhou('calango')) return;
  g.drawImage(F.img, F.col[q] * F.fw, c.dir * F.fh, F.fw, F.fh, Math.round(c.x) - F.ox, Math.round(c.y) - F.oy, F.fw, F.fh);
}

// ---------- moradores com rotina ----------
// ---------- construção: a fogueira que você monta (lenha + pederneira) ----------
const COZIDO = { peixe: 'peixeAssado', carneCrua: 'carneAssada', carneBicho: 'carneBichoAssada' };   // o que a brasa transforma
const temCru = () => Object.keys(COZIDO).some(id => conta(eu.corpo.grade, id) > 0);
const agoraMin = () => G.dia * 1440 + G.min;
function comecaMontar() {
  G.monta = { tipo: 'fogueira', x: eu.x, y: eu.y, ok: false };
  aviso('Escolha o lugar e aperte ' + rotulo('usar') + ' para montar. ' + rotulo('pausa') + ' desiste.', 3.5);
}
function passoMonta() {
  const m = G.monta, fx = Math.sin(eu.ang), fy = Math.cos(eu.ang);
  m.x = eu.x + fx * 60; m.y = eu.y + fy * 40 + 6;
  m.ok = conta(eu.corpo.grade, 'lenha') >= 3 && tem(eu.corpo, 'pederneira') &&
    M.coisas.every(c => c.tipo !== 'peca' || c.chao || Math.hypot(c.x - m.x, (c.y - m.y) * 1.5) > (c.caixas ? 150 : (c.raio || 20) + 46)) &&
    gente.every(p => p === eu || p.oculto || Math.hypot(p.x - m.x, p.y - m.y) > 40);
  const txt = m.ok ? 'Montar a fogueira aqui' : 'Aqui não dá para montar';
  if ($('dicaTexto').textContent !== txt) $('dicaTexto').textContent = txt;
  botao('dicaBotao', 'usar'); $('dica').classList.add('on');
  if (A.usar()) {
    if (!m.ok) { som.nao(); return; }
    tira(eu.corpo.grade, 'lenha', 3); acendeFogueira(m.x, m.y, agoraMin() + 8 * 60);
    G.monta = null; som.achou(); vibra(0.2, 60);
    aviso('Faísca, fumaça e fogo. A fogueira aguenta umas oito horas; mais lenha, mais tempo.', 4);
  }
}
function acendeFogueira(x, y, fim) {
  const p = cen.pecas.fogueira;
  const c = { tipo: 'peca', nome: 'fogueira', x, y, img: IMG.fogueira, ox: p.pe[0], oy: p.pe[1], raio: p.raio, fogo: true, feita: true, fim, r: 260, usa: 'lenhaFogo', alcance: 100 };
  M.coisas.push(c); M.fogos.push(c);
  return c;
}
function apagaFogueira(c) {
  M.coisas.splice(M.coisas.indexOf(c), 1); M.fogos.splice(M.fogos.indexOf(c), 1);
  if (Math.hypot(c.x - eu.x, c.y - eu.y) < 500) aviso('A fogueira virou brasa e apagou.', 2.5);
}
function passoFogueiras() { const chuva = VER.chove(); for (const f of M.fogos.slice()) if (f.feita) { if (chuva > 0.3 && Math.hypot(f.x - eu.x, f.y - eu.y) < 1500) f.fim -= chuva * 0.25; if (agoraMin() > f.fim) apagaFogueira(f); } }   // v62: a chuva come a fogueira

// ---------- os animais: a hiena-do-sal (em bando), a Couraça (enorme, territorial) e o Biscoito, o cachorro ----------
// Lutam com as mesmas regras de todo mundo: levam golpe, perdem equilíbrio, sangram, caem. Mordem em vez de golpear.
const FERA = {
  hiena: { nome: 'Hiena-do-sal', vida: 0.85, eq: 1.0, anda: 70, corre: 255, vista: 270, vistaNoite: 430, territorio: 900, carniceiro: true,
    morde: { dano: 0.095, alc: 76, prep: 0.3, bote: 0.2, rec: 0.55, salto: 420, eq: 0.12, cd: [0.9, 1.7] }, cai: [['carneBicho', 1], ['couro', 1]] },
  couraca: { nome: 'Couraça', vida: 4.5, eq: 3.4, anda: 52, corre: 120, vista: 400, vistaNoite: 400, territorio: 760, placas: true, grande: true,
    morde: { dano: 0.26, alc: 120, prep: 0.75, bote: 0.85, rec: 1.3, salto: 560, eq: 0.9, cd: [1.6, 2.6], investe: true, classe: 'clava', kg: 6,
      cauda: { dano: 0.18, alc: 190, prep: 0.55, bote: 0.25, rec: 0.9 } }, cai: [['carneBicho', 4], ['placaCouraca', 1]] },
  // v46: a raposa-do-sal (pequena, foge de gente, vive de carniça) e o fuçador (porco-da-areia de presas: na dele, mas investe se provocado)
  raposa: { nome: 'Raposa-do-sal', vida: 0.35, eq: 0.5, anda: 75, corre: 300, vista: 300, vistaNoite: 220, territorio: 1400, foge: true, carniceiro: true,
    morde: { dano: 0.05, alc: 60, prep: 0.2, bote: 0.15, rec: 0.4, salto: 360, eq: 0.08, cd: [0.8, 1.4] }, cai: [['carneBicho', 1]] },
  fucador: { nome: 'Fuçador', vida: 1.6, eq: 1.7, anda: 55, corre: 230, vista: 240, vistaNoite: 240, territorio: 800, neutro: true, carniceiro: true,
    morde: { dano: 0.13, alc: 82, prep: 0.45, bote: 0.4, rec: 0.8, salto: 470, eq: 0.35, cd: [1.2, 2.0], investe: true, classe: 'clava', kg: 3 }, cai: [['carneBicho', 3], ['couro', 1]] },
  cao: { nome: 'Biscoito', vida: 0.9, eq: 0.8, anda: 80, corre: 280, vista: 320, vistaNoite: 320, territorio: 9e9,
    morde: { dano: 0.06, alc: 70, prep: 0.2, bote: 0.18, rec: 0.45, salto: 380, eq: 0.14, cd: [0.8, 1.4] } },
};
Object.assign(FERA, FERA_NOVA);   // v56: os das terras novas
for (const t in FERA_NOVA) if (!FOLHA[t]) FOLHA[t] = FOLHA.hiena;   // só as medidas: enquanto a folha de verdade não chega, o bicho novo não aparece
const corpoDeBicho = () => { const c = novoCorpo(); c.eq.arma1 = null; c.eq.mochila = null; c.grade.l = []; return c; };
const fera = (tipo, x, y, extra = {}) => {
  const T = FERA[tipo];
  return lutador(T.nome, tipo, x, y, { fera: tipo, ...(tipo in ARTE.BICHOS ? { arte: tipo } : {}), raioP: T.raio || (T.grande ? 72 : 20), inimigo: tipo !== 'cao', vidaMax: T.vida, equil: T.eq, equilMax: T.eq, corpo: corpoDeBicho(),
    casa: { x, y }, ia: 'ronda', cd: 1, espera: R() * 4, recua: 0, ...extra });
};
const BANDOS = [[6600, 1800], [5600, 4300], [11000, 6300], [3000, 3700], [11800, 3600]].map(([x, y]) => estica(x, y));
const FERAS = [];
BANDOS.forEach(([x, y], b) => { for (let k = 0; k < 3; k++) FERAS.push(fera('hiena', x + (k - 1) * 70, y + (k % 2) * 50, { bando: b })); });
FERAS.push(fera('couraca', ...estica(5600, 6500)), fera('couraca', ...estica(12600, 2500)));
const CAO = fera('cao', LUGAR.cidade.x + 300, LUGAR.cidade.y + 140, { inimigo: false, usa: 'cao', alcance: 95, dono: false, confia: 0, modo: 'segue', caidoT: 0, fome: 0, sede: 0, ferido: 0 });
// v46: o Biscoito também tem fome, sede e ferimento. Não morre: fraco, senta e não briga; ferido, anda devagar.
const caoFraco = () => CAO.fome > 0.85 || CAO.sede > 0.85;
const caoRitmo = () => (1 - 0.35 * CAO.ferido) * (caoFraco() ? 0.6 : 1);
const AGUAS_NOVAS = () => [...PARADAS.map(([x, y]) => ({ x, y })), LAGO, LUGAR.vilapedra, LUGAR.mosteiro, ...VAZ.aguas()];
const AGUAS = ['fendas', 'poco', 'cisterna', 'oasis', 'cidade', 'guilda'];
// ---------- a parada no poço ----------
// você chega perto de um poço, torneira, lago ou aguada: quem anda com você e está com sede (ou com o cantil ou o barril por
// encher) vai até a água, bebe e volta. Quem não quer fica com você.
const ehFonte = c => !c.oculto && !c.seco && (c.usa === 'poco' || c.usa === 'torneira' || c.usa === 'lago' || c.usa === 'base' && c.base && c.base.t === 'poco' && !c.base.obra);
let FONTES = [], tFonte = 0;
const fontePerto = (o, r) => { let m = null, md = r; for (const c of FONTES) { const d = Math.hypot(c.x - o.x, c.y - o.y); if (d < md) { md = d; m = c; } } return m; };
const temFonte = o => !eu.sub && !o.sub && o.modo === 'segue' && !!fontePerto(o, 900);
const companhiaToda = () => { const m = merc(); return [...soltos(), ...(m && m.modo === 'segue' ? [m] : []), ...(CAO.dono ? [CAO] : []), ...CARGAS.filter(f => f.dono)]; };
function querAgua(o) {
  if (o.nosso) return o.need.sede > 0.15 || (o.corpo.agua || 0) < o.J.aguaMax();
  if (o === CAO) return CAO.sede > 0.12;
  if (o.carga) return o.sede > 0.12 || VAZ.faltaAgua(o.grade);
  return Math.abs(G.t - (o.bebeuEm ?? -999)) > 240;   // o contratado não tem sede contada: bebe quando passa por água, de tempos em tempos
}
function matouSede(o) {
  o.bebeuEm = G.t; o.vaiBeber = null;
  if (o.nosso) { o.need.sede = 0; o.corpo.agua = Math.max(o.corpo.agua || 0, o.J.aguaMax()); VAZ.enche(o.corpo.grade); }
  else { if (o === CAO || o.carga) o.sede = 0; if (o.carga && VAZ.enche(o.grade)) balao(o, 'Glub, glub', 1.4, 0); }
}
function passoFontes(dt) {
  if ((tFonte -= dt) > 0) return; tFonte = 0.4;
  FONTES = eu.sub ? [] : M.coisas.filter(c => Math.abs(c.x - eu.x) < 1900 && Math.abs(c.y - eu.y) < 1900 && ehFonte(c));
  const todos = companhiaToda(), briga = COM.foge() || [...bandidos, ...ferasBravas()].some(b => !b.caido && !b.oculto && b.ia === 'luta' && dist(b, eu) < 900);
  todos.forEach((o, i) => {
    if (o.caido || o.sub || briga || eu.carrega && o === eu.carrega || o.modo !== 'segue') { o.vaiBeber = null; return; }
    if (o.vaiBeber || !FONTES.length || Math.abs(G.t - (o.semAgua ?? -99)) < 4) return;
    const c = fontePerto(eu, 430) || (Math.max(o.nosso ? o.need.sede : o.sede || 0) > 0.6 ? fontePerto(o, 800) : null); if (!c || !querAgua(o)) return;
    let x, y; if (c.tipo === 'ponto') { x = c.x + (i - (todos.length - 1) / 2) * 46; y = c.y + 14 + (i % 2) * 12; }
    else {   // em volta da água, do lado de onde ele vem, cada um no seu canto
      const rx = c.aguada !== undefined ? 150 : 96 + (o.carga ? 34 : 0), usados = todos.filter(q => q !== o && q.vaiBeber && q.vaiBeber.c === c).map(q => q.vaiBeber.a); let a = Math.atan2((o.y - c.y) / 0.66, o.x - c.x), livre = false;
      for (let k = 0; k < 9; k++) { const b = a + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 0.62; if (usados.every(u => Math.abs(Math.atan2(Math.sin(b - u), Math.cos(b - u))) > 0.55)) { a = b; livre = true; break; } }
      if (!livre) return;   // roda cheia: espera alguém sair
      x = c.x + Math.cos(a) * rx; y = c.y + Math.sin(a) * rx * 0.66; o.vaiBeber = { c, x, y, a, t: 0, bebe: 0 }; return;
    }
    o.vaiBeber = { c, x, y, a: i, t: 0, bebe: 0 };
  });
}
// a ida e o gole. Devolve true enquanto ele cuida disso (o resto do passo não roda)
function indoBeber(o, dt, vel) {
  const v = o.vaiBeber; if (!v) return false;
  v.t += dt; const dx = v.x - o.x, dy = v.y - o.y, d = Math.hypot(dx, dy), larga = v.t > 9 || dist(o, eu) > 1100 || !ehFonte(v.c);
  if (larga && !v.bebe) { o.vaiBeber = null; o.semAgua = G.t; return false; }
  if (!v.bebe && d > 14 && !(v.t > 3.5 && Math.hypot(v.c.x - o.x, v.c.y - o.y) < (v.t > 6 ? 270 : 200))) {   // com o poço cheio de gente, bebe de onde conseguiu chegar
    anda(o, dx / d * vel, dy / d * vel * 0.78, dt); return true; }
  if (!v.bebe) { v.bebe = 0.01; o.ang = angDe(v.c.x - o.x, v.c.y - o.y); o.dir = dirDe(o.ang); if (o.nosso) { o.J.gesto('bebe', 1.6, () => matouSede(o)); return true; } if (naTela(o)) { som.em(o.x).bebe(); balao(o, o === CAO || o.carga ? 'Slurp' : 'Glub, glub', 1.2, 0); } }
  anda(o, 0, 0, dt); v.bebe += dt; if (v.bebe > (o.nosso ? 3 : 1.7)) matouSede(o); return true;
}
function passoCao(min) {
  if (!CAO.dono) return;
  const calor = hora() >= 10 && hora() < 16 ? 1.3 : 1;
  CAO.fome = Math.min(1, CAO.fome + min / (20 * 60));
  CAO.sede = Math.min(1, CAO.sede + min / (10 * 60) * calor);
  if (CAO.fome > 0.7 && !CAO.caido) for (const f of CARGAS) { const id = f.dono && !!f.sub === !!CAO.sub && dist(f, CAO) < 500 && CARNE_DO_CAO.find(q => conta(f.grade, q) > 0); if (id) { comeDaCarga(CAO, f, id, 0.7); break; } }   // só da carga do bicho, nunca da sua mochila
  if (!CAO.caido && !CAO.sub && !CAO.vaiBeber && !temFonte(CAO) && (AGUAS.some(k => dist(CAO, LUGAR[k]) < (k === 'cidade' ? 1200 : 520)) || AGUAS_NOVAS().some(a => dist(CAO, a) < (a.rx || 0) + 520))) {
    if (CAO.sede > 0.3 && !G.avisou.caoBebe) { G.avisou.caoBebe = 1; balao(CAO, 'Slurp', 1.2, 0); }
    CAO.sede = 0;
  } else G.avisou.caoBebe = 0;
  CAO.ferido = Math.max(0, CAO.ferido - min / (2 * 1440) * (CAO.fome < 0.6 && CAO.sede < 0.6 ? 1 : 0.3));
  const avisa = (k, v, txt) => { if (v && G.t > (G.avisou[k] || 0)) { G.avisou[k] = G.t + 70; IMS.sinal(k, txt, CAO, 'Hmmm...', 'ganido'); } else if (!v) G.avisou[k] = 0; };
  avisa('caoFome', CAO.fome > 0.7, 'O Biscoito cheira sua mochila e choraminga. Está com fome.');
  avisa('caoSede', CAO.sede > 0.7, 'O Biscoito está de língua de fora. Precisa de água.');
  avisa('caoFraco', caoFraco(), 'O Biscoito está fraco demais para brigar. Dê comida e água para ele.');
}

FERAS.push(CAO);
// v42: o bando do oásis, com uma hiena-mãe maior e mais dura (bebem lá à noite)
for (let k = 0; k < 3; k++) FERAS.push(fera('hiena', LUGAR.oasis.x - 520 + k * 80, LUGAR.oasis.y - 560 + (k % 2) * 50, { bando: 9 }));
FERAS.push(fera('hiena', LUGAR.oasis.x - 440, LUGAR.oasis.y - 640, { bando: 9, nome: 'Hiena-mãe', vidaMax: 1.8, equilMax: 1.7, equil: 1.7, mae: true }));
// v46 (no fim da lista, para os saves antigos, que guardam os bichos pela ordem): raposas aos pares e fuçadores em dupla, espalhados pelo deserto vazio
[[8200, 900], [2600, 6800], [12500, 1800], [14800, 6200], [5200, 9000], [11000, 9800]].forEach(([x, y], k) => { for (let j = 0; j < 2; j++) FERAS.push(fera('raposa', ...estica(x + j * 60, y + j * 30), { bando: 20 + k })); });
[[9500, 1600], [4200, 6800], [16000, 4000], [13500, 11000]].forEach(([x, y], k) => { for (let j = 0; j < 2; j++) FERAS.push(fera('fucador', ...estica(x + j * 90, y + j * 40), { bando: 30 + k })); });
// ---------- v49: bichos de carga da Guilda (só carregam: ninguém monta). No fim da lista, por causa dos saves. ----------
// Seguem ou ficam, têm fome, sede e ferimento, bebem sozinhos perto de água e não morrem: caídos, levantam quando a briga acaba.
// A carga abre como um baú, ao lado da mochila. Carga pesada deixa o bicho mais lento.
FERA.corcunda = { nome: 'Corcunda', vida: 2.6, eq: 3, anda: 46, corre: 120, vista: 0, vistaNoite: 0, territorio: 9e9,
  morde: { dano: 0.05, alc: 80, prep: 0.5, bote: 0.3, rec: 1, salto: 200, eq: 0.2, cd: [2, 3] } };
FERA.garapa = { nome: 'Garapa', vida: 1.5, eq: 1.6, anda: 62, corre: 190, vista: 0, vistaNoite: 0, territorio: 9e9,
  morde: { dano: 0.04, alc: 70, prep: 0.4, bote: 0.25, rec: 0.8, salto: 260, eq: 0.15, cd: [2, 3] } };
const CARGA = {
  corcunda: { preco: 520, gw: 12, gh: 10, kg: 120, fome: 1, sede: 1, raio: 46, ela: true, desc: 'grande e lenta, leva quase uma barraca inteira' },
  garapa: { preco: 300, gw: 8, gh: 6, kg: 55, fome: 0.8, sede: 0.4, raio: 30, ela: true, desc: 'lagarto ligeiro, leva menos e quase não sente sede' },
  bode: { preco: 390, gw: 9, gh: 7, kg: 75, fome: 0.7, sede: 0.35, raio: 34, ela: false, dono: 'do Rosalvo', quem: 'o Rosalvo, na Vila na Pedra', desc: 'dois cestos altos e estreitos: leva menos que a Corcunda, anda mais depressa e bebe pouco' },
};
FOLHA.bode = FOLHA.hiena;   // só as medidas, até a folha dele chegar
FERA.bode = { nome: 'Bode-de-fenda', vida: 1.9, eq: 2.6, anda: 64, corre: 205, vista: 0, vistaNoite: 0, territorio: 9e9, morde: { dano: 0.05, alc: 74, prep: 0.45, bote: 0.25, rec: 0.9, salto: 240, eq: 0.3, cd: [2, 3] } };
Object.assign(CARGA, CARGA_VIDAS); Object.assign(FERA, FERA_VIDAS); for (const k in CARGA_VIDAS) FOLHA[k] = FOLHA.hiena;   // os cinco das regiões vivas
const novaCarga = tipo => novaGrade(CARGA[tipo].gw, CARGA[tipo].gh);
CARGAS.push(...['corcunda', 'garapa'].map((tipo, i) => fera(tipo, LUGAR.guilda.x + 400 + i * 260, LUGAR.guilda.y - 150, { inimigo: false, usa: 'carga', alcance: 140, carga: tipo, raioP: CARGA[tipo].raio,
  dono: false, modo: 'segue', caidoT: 0, fome: 0, sede: 0, ferido: 0, grade: novaCarga(tipo), ela: true })));
FERAS.push(...CARGAS);
// v53: dois bandos de hienas na planície branca (no fim da lista, por causa dos saves)
[[33300, 11900], [37400, 5300]].forEach(([x, y], b) => { for (let k = 0; k < 3; k++) FERAS.push(fera('hiena', x + (k - 1) * 70, y + (k % 2) * 50, { bando: 40 + b })); });
// v56: os bichos das terras novas (no fim da lista, por causa dos saves)
gruposNovos().forEach(([tipo, x, y, n], b) => { for (let k = 0; k < n; k++) FERAS.push(fera(tipo, x + (k % 3) * 74 - (n > 1 ? 74 : 0), y + Math.floor(k / 3) * 60 + (k % 2) * 34, n > 1 ? { bando: 100 + b, lado: k % 2 ? 1 : -1 } : {})); });
const aguaPerto = f => { let m = null, md = 9000; for (const [x, y] of PARADAS) { const d = Math.hypot(x - f.x, y - f.y); if (d < md) { md = d; m = { x, y }; } } return m; };
const cargaDe = tipo => CARGAS.find(c => c.carga === tipo);
const oBicho = f => (f.ela ? 'a ' : 'o ') + f.nome;
const pesoCarga = f => pesoTotal({ grade: f.grade, eq: {} });
const cargaRitmo = f => (1 - 0.35 * f.ferido) * ((f.oleo || 0) > 0.85 ? 0.45 : 1) * (f.fome > 0.85 || f.sede > 0.85 ? 0.6 : 1) * (1 - 0.35 * Math.min(1, pesoCarga(f) / CARGA[f.carga].kg));
function comeDaCarga(quem, f, id, enche) {
  tira(f.grade, id, 1); quem.fome = Math.max(0, quem.fome - enche); if (naTela(quem) && !!quem.sub === !!eu.sub) { balao(quem, 'Nhoc, nhoc', 1.4, 0); som.come(); }
  if (!G.avisou.comeCarga) { G.avisou.comeCarga = 1; const n = quem === CAO ? 'O Biscoito' : oBicho(quem)[0].toUpperCase() + oBicho(quem).slice(1); aviso(n + ' estava com fome e comeu do que ' + oBicho(f) + ' leva.', 4); }
}
const CARNE_DO_CAO = ['carneBicho', 'carneCrua', 'carneBichoAssada', 'carneAssada', 'carne'];
function passoCargas(min) {
  const calor = hora() >= 10 && hora() < 16 ? 1.3 : 1;
  for (const f of CARGAS) {
    if (!f.dono) continue;
    const C = CARGA[f.carga];
    if (C.oleo) f.oleo = Math.min(1, (f.oleo || 0) + min / (30 * 60));   // a Mula-de-ferro só pede óleo
    f.fome = Math.min(1, f.fome + min / (18 * 60) * C.fome);
    f.sede = Math.min(1, f.sede + min / (10 * 60) * calor * C.sede * (1 + (VAZ.sede(f) - 1) * 0.5));
    const k = 'carga' + f.carga;
    if (f.fome > 0.7 && !f.caido && conta(f.grade, 'forragem') > 0) comeDaCarga(f, f, 'forragem', 0.75);   // 26/12 (save do Caio): com forragem na própria carga, o bicho se serve
    if (!f.caido && !f.sub && !f.vaiBeber && !temFonte(f) && (AGUAS.some(a => dist(f, LUGAR[a]) < (a === 'cidade' ? 1200 : 560)) || AGUAS_NOVAS().some(a => dist(f, a) < (a.rx || 0) + 560))) {
      if (f.sede > 0.3 && !G.avisou[k + 'Bebe']) { G.avisou[k + 'Bebe'] = 1; balao(f, 'Slurp', 1.2, 0); }
      f.sede = 0; if (VAZ.enche(f.grade)) { balao(f, 'Glub, glub', 1.4, 0); if (naTela(f)) som.bebe(); }   // v74: o barril enche sozinho perto da água
    } else G.avisou[k + 'Bebe'] = 0;
    f.ferido = Math.max(0, f.ferido - min / (2 * 1440) * (f.fome < 0.6 && f.sede < 0.6 ? 1 : 0.3));
    const avisa = (kk, v, txt, dito) => { if (v && G.t > (G.avisou[kk] || 0)) { G.avisou[kk] = G.t + 70; IMS.sinal(kk, txt, f, dito, null); } else if (!v) G.avisou[kk] = 0; };
    const Nome = oBicho(f)[0].toUpperCase() + oBicho(f).slice(1);
    if (C.oleo) { avisa(k + 'Oleo', f.oleo > 0.7, Nome + ' range a cada passo. Precisa de óleo.', 'Nhéc... nhéc'); continue; }
    avisa(k + 'Fome', f.fome > 0.7, Nome + ' fuça a areia atrás de capim. Precisa de forragem.', 'Fuç, fuç');
    avisa(k + 'Sede', f.sede > 0.7, Nome + ' arfa de língua seca. Precisa de água.', 'Fuuuh...');
  }
}
function passoCargaAnda(f, dt, vai) {
  const T = FERA[f.fera];
  if (!f.dono) {   // à venda: fica no estábulo, mexendo devagar
    if (!f.passeio || f.espera <= 0) { f.espera = entre(4, 9); f.passeio = { x: f.casa.x + entre(-70, 70), y: f.casa.y + entre(-30, 30) }; }
    vai(f.passeio.x, f.passeio.y, T.anda * 0.6); return;
  }
  if (f.modo !== 'segue' || !!f.sub !== !!eu.sub) { anda(f, 0, 0, dt); return; }
  if (indoBeber(f, dt, T.anda * 1.6 * cargaRitmo(f))) return;
  const d = Math.hypot(eu.x - f.x, eu.y - f.y), atras = 120 + CARGA[f.carga].raio;
  if (d > Math.max(1800, VW * 0.65)) { f.x = eu.x - Math.sin(eu.ang) * atras; f.y = eu.y - Math.cos(eu.ang) * atras * 0.6; }
  else if (d > atras + 40) vai(...COM.guia(f, eu.x - Math.sin(eu.ang) * atras, eu.y - Math.cos(eu.ang) * atras * 0.6, dt), (d > 420 ? T.corre : eu.correndo ? T.corre * 0.8 : T.anda * 1.5) * cargaRitmo(f));
  else anda(f, 0, 0, dt);
}
// sem uma perna: subir nas costas de alguém, e descer
const subir = o => (eu.levado === o ? [{ txt: o.fera ? 'Descer' : 'Me põe no chão', f: () => MEMB.solta(o.fera ? '' : 'Devagar.') }] : MEMB.semPerna(eu) && !eu.levado ? [{ txt: o.fera ? 'Subir, deitado na carga' : 'Me carrega', desc: 'Vocês vão no passo ' + (o.fera ? 'do bicho' : 'de quem leva') + '. Com perigo perto, você volta para o chão.', off: !!MEMB.podeLevar(o), porque: MEMB.podeLevar(o), f: () => MEMB.leva(o) }] : []);
function falaCarga(f) {
  const corpo = eu.corpo, Nome = oBicho(f)[0].toUpperCase() + oBicho(f).slice(1);
  if (!f.dono) { const C = CARGA[f.carga]; som.nao(); aviso(C.dono ? Nome + ' é ' + C.dono + '. Quem vende é ' + C.quem + '.' : Nome + ' é da Guilda. Quem vende os bichos é a Odete, no armazém.', 3); return; }
  escolhas(f.nome, [
    ...subir(f),
    { txt: 'Abrir a carga', f: () => abrePainel(ctxPainel, 'inventario', { nome: 'Carga d' + oBicho(f), grade: f.grade, bau: true }) },
    f.modo === 'segue' ? { txt: 'Fica aqui', f: () => { f.modo = 'fica'; aviso(Nome + ' para e fica esperando.', 2.5); } }
      : { txt: 'Vem comigo', f: () => { f.modo = 'segue'; balao(f, 'Hrrm', 1.2, 0); } },
    CARGA[f.carga].oleo && conta(corpo.grade, 'oleo') > 0 && { txt: 'Pôr óleo', off: (f.oleo || 0) < 0.15 && f.vida >= 0.9, porque: 'O tanque está cheio.', f: () => { tira(corpo.grade, 'oleo', 1); f.oleo = 0; f.vida = Math.min(1, f.vida + 0.3); som.bebe(); aviso(Nome + ' engasga, tosse e volta a girar macio.', 2.6); } },
    !CARGA[f.carga].oleo && conta(corpo.grade, 'forragem') > 0 && (f.fome > 0.2 || f.vida < 0.9) && { txt: 'Dar forragem', f: () => { tira(corpo.grade, 'forragem', 1); f.fome = Math.max(0, f.fome - 0.75); f.vida = Math.min(1, f.vida + 0.3); som.come(); } },
    !CARGA[f.carga].oleo && corpo.agua > 0 && f.sede > 0.25 && { txt: 'Dar água do cantil', f: () => { corpo.agua--; f.sede = Math.max(0, f.sede - 0.5); som.bebe(); balao(f, 'Slurp', 1.2, 0); } },
    f.ferido > 0.15 && conta(corpo.grade, 'trapos') > 0 && { txt: 'Enfaixar (trapos)', f: () => { tira(corpo.grade, 'trapos', 1); f.ferido = Math.max(0, f.ferido - 0.5); som.enfaixa(); aviso(Nome + ' bufa, mas deixa.', 2.5); } },
    ...VAZ.noBicho(f),
    { txt: 'Ver como está', f: () => aviso(Nome + ' está ' + (estadoCarga(f) || 'bem') + '. ' + (pesoCarga(f) > CARGA[f.carga].kg * 0.75 ? 'A carga está pesada.' : pesoCarga(f) > 1 ? 'A carga está boa.' : 'A carga está vazia.'), 3) },
  ].filter(Boolean));
}
function estadoCarga(f) {
  return [f.oleo > 0.7 ? 'sem óleo' : '', f.fome > 0.7 ? 'com fome' : '', f.sede > 0.7 ? 'com sede' : '', f.ferido > 0.5 ? 'machucad' + (f.ela ? 'a' : 'o') : f.ferido > 0.15 ? 'mancando' : ''].filter(Boolean).join(', ').replace(/, ([^,]*)$/, ' e $1');
}
function compraCarga(tipo) {
  const f = cargaDe(tipo), C = CARGA[tipo], corpo = eu.corpo;
  const n = tipo === 'corcunda' || tipo === 'garapa' ? FAC.preco('guilda', C.preco) : C.preco;
  if (corpo.cunhas < n) { som.nao(); aviso('Faltam cunhas.', 2); return; }
  corpo.cunhas -= n; som.moeda(); som.missao();
  Object.assign(f, { dono: true, modo: 'segue', fome: 0, sede: 0, ferido: 0, caido: false, vida: 1 });
  guarda(f.grade, C.oleo ? 'oleo' : 'forragem', 2); f.oleo = 0; f.oculto = false; f.nada = !!C.anda;
  if (!C.dono) aprende('guilda');
  aviso((oBicho(f)[0].toUpperCase() + oBicho(f).slice(1)) + (f.ela ? ' agora é sua. Fale com ela' : ' agora é seu. Fale com ele') + ' para abrir a carga, mandar ficar ou dar forragem.', 5);
}
gente.push(...FERAS);
const ferasBravas = () => { if (NO_PASSO.f !== NO_PASSO.n) { NO_PASSO.f = NO_PASSO.n; NO_PASSO.feras = FERAS.filter(f => f.inimigo && !f.caido && !f.oculto); } return NO_PASSO.feras.filter(podeAcertar); };
const podeAcertar = f => f.inimigo && !f.caido && !f.oculto && !(f.alto > 30) && !(f.some && !FERA[f.fera].neutro);   // quem voa ou está enterrado não se acerta
function quadroFera(p) {
  if (p.caido) return 'caido';
  if (p.estado === 'dano' || p.estado === 'atordoado') return 'dano';
  if (p.estado === 'morde' && p.acao && p.acao.cauda) return p.acao.t < p.acao.prep ? (p.acao.cauda < 0 ? 'cauda2' : 'cauda1') : p.acao.t < p.acao.prep + p.acao.bote ? (p.acao.cauda < 0 ? 'cauda1' : 'cauda2') : 'parado';
  if (p.estado === 'morde' && p.acao) return p.acao.t < p.acao.prep ? 'golpe1' : p.acao.t < p.acao.prep + p.acao.bote ? 'golpe2' : 'parado';
  if (p.fera in FERA_NOVA) { const q = quadroNovo(p, FERA[p.fera]); if (q) return q; }
  if (p.ferida) { const q = FER.quadro(p); if (q) return q; }
  if (p.anda) return (p.correndo ? 'corre' : 'passo') + (1 + (arteDe(p) ? Math.floor(p.ph) % 8 : Math.floor(p.ph / 2) % 4));
  return 'parado';
}
function armaDeFera(f) {
  const m = FERA[f.fera].morde;
  return { nome: FERA[f.fera].nome, classe: m.classe || 'lamina', dano: m.dano, eq: m.eq, arco: 0.2, alc: m.alc, kg: m.kg || 0.8 };
}
function comecaMordida(f, alvo) {
  const m = FERA[f.fera].morde;
  const da = difAng(f.ang, angDe(alvo.x - f.x, alvo.y - f.y));
  if (m.cauda && Math.abs(da) > 1.9 && dist(f, alvo) < m.cauda.alc + 20) {   // quem vai por trás leva a rabada: ela não vira, varre
    f.estado = 'morde'; f.acao = { t: 0, prep: m.cauda.prep, bote: m.cauda.bote, rec: m.cauda.rec, bateu: new Set(), alvo, cauda: da > 0 ? 1 : -1 };
    f.cd = entre(m.cd[0], m.cd[1]); if (naTela(f)) som.em(f.x).rosna(true); return;
  }
  f.estado = 'morde'; f.ang = angDe(alvo.x - f.x, alvo.y - f.y); f.dir = dirDe(f.ang);
  f.acao = { t: 0, prep: m.prep, bote: m.bote, rec: m.rec, bateu: new Set(), alvo };
  f.cd = entre(m.cd[0], m.cd[1]);
  if (naTela(f)) { if (FERA[f.fera].grande) { som.em(f.x).rosna(true); G.tremor = Math.max(G.tremor, 0.1); } else if (R() < 0.5) som.em(f.x).rosna(); }
}
function passoMordida(f, dt) {
  const a = f.acao, m = FERA[f.fera].morde, T = FERA[f.fera];
  a.t += dt;
  if (a.cauda) {
    f.vx *= Math.pow(0.002, dt); f.vy *= Math.pow(0.002, dt);
    if (a.t > a.prep && a.t < a.prep + a.bote) {
      const fx = Math.sin(f.ang), fy = Math.cos(f.ang), C = m.cauda;
      if (naTela(f) && R() < dt * 60) G.poeira.push({ x: f.x - fx * 110 + entre(-60, 60), y: f.y - fy * 60 + entre(-20, 20), vx: entre(-120, 120), vy: entre(-50, -10), t: 0, v: 0.6, tam: 3, c: AREIA[3] });
      for (const o of [eu, ...amigos(), ...guardasNaLuta()]) {
        if (o.caido || o.oculto || a.bateu.has(o)) continue;
        const dx = o.x - f.x, dy = (o.y - f.y) * 1.6, d = Math.hypot(dx, dy);
        if (d > C.alc || d < 0.01 || (dx * fx + dy * fy) / d > -0.1) continue;   // só pega quem está atrás
        a.bateu.add(o); som.em(f.x).pisada();
        recebe(o, f, C.dano, true, armaDeFera(f), dx / d, dy / d);
        if (!o.caido && o.estado !== 'rola') { o.equil = -1; o.vx += dx / d * 380; o.vy += dy / d * 240; }
      }
    } else if (a.t >= a.prep + a.bote + a.rec) { f.estado = 'livre'; f.acao = null; }
    return;
  }
  if (a.t < a.prep) {   // prepara: encara o alvo e para (é a hora de rolar ou bloquear)
    if (a.alvo && !a.alvo.caido) { const al = angDe(a.alvo.x - f.x, a.alvo.y - f.y); f.ang += clamp(difAng(f.ang, al), -(T.grande ? 2 : 6) * dt, (T.grande ? 2 : 6) * dt); f.dir = dirDe(f.ang); }
    f.vx *= Math.pow(0.002, dt); f.vy *= Math.pow(0.002, dt);
    if (T.grande && R() < dt * 30) G.poeira.push({ x: f.x + entre(-30, 30), y: f.y, vx: entre(-40, 40), vy: entre(-30, -5), t: 0, v: 0.5, tam: 2, c: AREIA[3] });
  } else if (a.t < a.prep + a.bote) {   // o bote (ou a investida): avança rápido e morde o que estiver na frente
    const k = (a.t - a.prep) / a.bote, v = m.salto * (m.investe ? 1 : 1 - k * 0.6);
    f.vx = Math.sin(f.ang) * v; f.vy = Math.cos(f.ang) * v / 1.6;
    if (m.investe && naTela(f) && R() < dt * 40) G.poeira.push({ x: f.x + entre(-40, 40), y: f.y, vx: -f.vx * 0.2 + entre(-30, 30), vy: entre(-50, -10), t: 0, v: 0.6, tam: 3, c: AREIA[3 + (R() < 0.5 ? 1 : 0)] });
    if (m.investe && Math.floor(a.t * 6) !== Math.floor((a.t - dt) * 6) && Math.hypot(f.x - eu.x, f.y - eu.y) < 700) { som.em(f.x).pisada(); G.tremor = Math.max(G.tremor, 0.12); }
    const ar = armaDeFera(f), fx = Math.sin(f.ang), fy = Math.cos(f.ang);
    const alvos = f.inimigo ? [eu, ...amigos(), ...guardasNaLuta()] : [...ferasBravas(), ...bandidos.filter(b => !b.caido && b.ia === 'luta')];
    for (const o of alvos) {
      if (o.caido || o.oculto || a.bateu.has(o)) continue;
      const dx = o.x - f.x, dy = (o.y - f.y) * 1.6, d = Math.hypot(dx, dy);
      if (d > m.alc + 18 || d < 0.01 || (dx * fx + dy * fy) / d < 0.25) continue;
      a.bateu.add(o); som.em(f.x).mordida();
      recebe(o, f, m.dano, !!m.investe, ar, dx / d, dy / d);
      if (m.veneno && !o.caido && o.estado !== 'rola' && !ehMaquina(o)) { o.st = o.st || {}; o.st.veneno = Math.max(o.st.veneno || 0, 8); if (o === eu && !G.avisou.efveneno) { G.avisou.efveneno = 1; aviso('Envenenado: a vida cai aos poucos.', 3); } }
      if (m.investe && !o.caido && o.estado !== 'rola') { o.equil = -1; o.vx += fx * 420; o.vy += fy * 260; }   // a investida joga longe
      if (!m.investe) { f.recua = 0.5; break; }
    }
  } else {   // recupera: a hora de bater nela
    f.vx *= Math.pow(0.0005, dt); f.vy *= Math.pow(0.0005, dt);
    if (a.t >= a.prep + a.bote + a.rec) { f.estado = 'livre'; f.acao = null; }
  }
}
function passoFera(f, dt) {
  const T = FERA[f.fera];
  if (f.caido) {
    if (f === CAO && f.dono) { f.caidoT -= dt; if (f.caidoT <= 0 && !ferasBravas().some(b => dist(b, f) < 500)) { Object.assign(f, { caido: false, vida: 0.4, estado: 'livre', acao: null, st: {} }); aviso('O Biscoito se levanta, mancando, e abana o rabo.', 2.5); } }
    if (f.carga) { f.caidoT -= dt; if (f.caidoT <= 0 && ![...ferasBravas(), ...bandidos.filter(b => !b.caido && b.ia === 'luta')].some(b => dist(b, f) < 500)) { Object.assign(f, { caido: false, vida: 0.4, estado: 'livre', acao: null, st: {} }); if (f.dono) aviso(oBicho(f)[0].toUpperCase() + oBicho(f).slice(1) + ' se levanta, bufando.', 2.5); } }
    return;
  }
  const longe = Math.hypot(f.x - eu.x, f.y - eu.y) > 2400;
  if (longe && f !== CAO && !(f.carga && f.dono && f.modo === 'segue')) return;   // longe de tudo: o bicho espera parado (não gasta conta)
  passoLutador(f, dt);
  if (!f.caido && UTI.fora(f, dt)) return;
  if (f.caido) return;
  if (f.presa) { f.vx = f.vy = 0; f.anda = false; f.estado = 'livre'; f.ia = 'anda'; if (naTela(f) && R() < dt * 0.25) { f.dir = f.dir === 2 ? 6 : 2; f.ang = f.dir * Math.PI / 4; som.em(f.x).ganido(); } return; }   // v62: no laço da Dona Serra
  if (SOLO.fera(f, dt)) return;   // os três grandes (solo.js): antes da mordida, que é quando eles fazem o que é deles
  if (f.estado === 'morde') { passoMordida(f, dt); move(f, dt); return; }
  if (f.estado !== 'livre') { move(f, dt); return; }
  f.cd -= dt; f.recua -= dt; f.espera -= dt;
  const noite = escuridao() > 0.55;
  const vai = (x, y, vel) => { const dx = x - f.x, dy = y - f.y, dd = Math.hypot(dx, dy); if (dd < 10) { anda(f, 0, 0, dt); return true; } anda(f, dx / dd * vel, dy / dd * vel * 0.78, dt); return false; };
  let alvo = null;
  // quase morto: gane uma vez, larga a briga e foge mancando de quem está perto. Só volta a brigar depois de se refazer (sem esta
  // folga entre 0,25 e 0,45 ele fugia e voltava a cada quadro, rosnando e ganindo sessenta vezes por segundo)
  if (f.inimigo && !T.grande && !T.foge && !T.voa) {
    if (!f.fraco && f.vida < 0.25) { f.fraco = f.fugiu = true; f.raiva = 0; if (naTela(f)) som.em(f.x).ganido(); }
    if (f.fraco) {
      f.ia = 'volta'; f.some = false; f.come = null; f.vida += dt * 0.004;
      if (f.vida >= 0.45) f.fraco = f.fugiu = false;
      const de = [eu, ...amigos()].filter(o => !o.caido && !o.oculto && dist(f, o) < 600).sort((p, q) => dist(f, p) - dist(f, q))[0];
      if (de) { const a = angDe(f.x - de.x, f.y - de.y); anda(f, Math.sin(a) * T.corre * 0.6, Math.cos(a) * T.corre * 0.6 * 0.78, dt); }
      else vai(f.casa.x, f.casa.y, T.anda * 1.6);
      move(f, dt); return;
    }
  }
  if (f.fera in FERA_NOVA && jeito(f, T, dt, { eu, amigos, dist, anda, entre, R, som, naTela, noite, hora: hora(), carcacaPerto, aguaPerto, feras: FERAS, larga: (id, x, y) => largaChao(id, 1, null, x, y) })) { if (f.ia !== 'voa') move(f, dt); return; }
  const temor = f.ia !== 'luta' && SOLO.medo(f); if (temor) { const a = angDe(f.x - temor.x, f.y - temor.y); anda(f, Math.sin(a) * T.corre * 0.55, Math.cos(a) * T.corre * 0.43, dt); f.ia = 'volta'; move(f, dt); return; }   // um dos grandes por perto: todos saem da frente
  if (f.inimigo) {
    if (T.foge) {   // a raposa não briga: se alguém chega perto, some correndo (e volta para a carniça depois)
      const perto = [eu, ...amigos(), CAO].find(o => !o.caido && !o.oculto && (o !== CAO || CAO.dono) && dist(f, o) < (eu.agachado && o === eu ? 140 : T.vista));
      if (perto) { f.ia = 'foge'; f.de = perto; f.come = null; if (T.junto) for (const o of FERAS) if (o.bando === f.bando && !o.caido && o.ia !== 'foge') Object.assign(o, { ia: 'foge', de: perto, espera: 1.5 }); if (f.espera > 1.5) f.espera = 1.5; if (naTela(f) && R() < dt * 2) som.em(f.x).ganido(); }
      else if (f.ia === 'foge' && f.espera <= 0) f.ia = 'volta';
    } else if (f.ia !== 'luta' && !G.evento && !(eu.furtivo > 0) && !(T.neutro && f.vida >= 0.999) && !T.sob) {   // o fuçador só briga se apanhou
      let vista = noite ? T.vistaNoite : T.vista;
      if (T.noturno && hora() >= 6.5 && hora() < 16.5) vista *= 0.3;   // de dia, o gato dorme à sombra
      if (T.faro) vista *= 1 + Math.min(1.6, (eu.sangra || 0) * 6);   // a Mãe sente o sangue
      if (eu.agachado) vista *= 0.55 * (1 - tk('furtivo') * 0.012);
      if (eu.corpo.lampiaoAceso && escuridao() > 0.3) vista *= 1.4;
      vista *= visTorm() * SOLO.visto(); if (SOLO.manso(f)) vista = 0;
      if (noiteBrava() && f.fera === 'hiena') vista *= 1.3;
      if (eu.correndo) vista *= 1.2;
      if (VID.cargaPerto('barulho', 500)) vista *= 1.35;   // a Mula-de-ferro se ouve de longe
      if (VID.calmo()) vista *= 0.4;   // cheiro-de-mato, ou o Capivarão do lado
      if (f.fera === 'mae' && G.can.paz) vista = 0;   // você devolveu o ovo
      if (f.medo > G.t) vista = 0;   // correu do rojão
      if (f.cansou > G.t) vista = Math.min(vista, 130);
      const viu = [eu, ...amigos()].find(o => !o.caido && dist(f, o) < vista && (Math.hypot(o.x - f.casa.x, o.y - f.casa.y) < T.territorio * (noiteBrava() && f.fera === 'hiena' ? 1.8 : 1) || dist(f, o) < 200 && !f.fugiu))
        || guardasNaLuta().find(gd => gd.alvoLuta === f && dist(gd, f) < 320);
      if (viu) {
        f.ia = 'luta'; som.em(f.x).rosna(!!T.grande);
        if (f.bando !== undefined) for (const o of FERAS) if (o.bando === f.bando && !o.caido) o.ia = 'luta';
        aprende(f.fera === 'couraca' ? 'couraca' : f.fera === 'hiena' ? 'hienas' : null);
        if (T.cartaz) { if (!G.avisou[f.fera]) { G.avisou[f.fera] = 1; cartaz(...T.cartaz, f.fera in UNICOS ? `arte/retratos/${f.fera}.jpg?v=95` : urlSimbolo('bicho_couraca')); } }
        else if (T.grande && !G.avisou.couraca) { G.avisou.couraca = 1; cartaz('A Couraça', 'Grande demais. Fuja, ou ache o lado mole.', urlSimbolo('bicho_couraca')); }
      }
    }
    if (f.ia === 'luta') {
      let md = 1e9;
      for (const o of [eu, ...amigos(), ...guardasNaLuta().filter(gd => gd.alvoLuta === f)]) if (!o.caido && !(o === eu && G.evento)) { const d = dist(f, o) * pesoAlvo(o, f); if (d < md) { md = d; alvo = o; } }
      // desiste só se você fugiu de verdade (longe dela e longe da casa dela) ou se está quase morta
      const bravo = G.t < (f.raiva || 0), longeCasa = alvo && Math.hypot(alvo.x - f.casa.x, alvo.y - f.casa.y) > T.territorio * (bravo ? 3 : 2);
      const fugiu = alvo && dist(f, alvo) > (bravo ? 1100 : 700);
      const cacou = alvo && !T.sob && COM.foge() && dist(f, alvo) > 110 && Math.hypot(alvo.x - f.casa.x, alvo.y - f.casa.y) > T.territorio * 1.15;   // você correu para fora do território dela
      if (cacou) f.cansou = G.t + 12;
      if (!alvo || cacou || (longeCasa && fugiu) || Math.hypot(f.x - f.casa.x, f.y - f.casa.y) > T.territorio * 4) {
        f.ia = 'volta'; alvo = null; f.fugiu = false;
      }
    }
  } else if (f === CAO && f.dono && f.modo === 'segue' && !COM.foge() && !caoFraco() && CAO.ferido < 0.7) {   // o Biscoito briga com o que ameaça você (fraco ou muito ferido, não)
    let md = 460;
    for (const o of [...ferasBravas().filter(b => b.ia === 'luta'), ...bandidos.filter(b => !b.caido && !b.arena && b.ia === 'luta')]) { const d = Math.min(dist(o, eu), dist(o, f)); if (d < md && !COM.tapado(f, o)) { md = d; alvo = o; } }
    if (!alvo && f.espera <= 0 && [...ferasBravas(), ...bandidos.filter(b => !b.caido && !b.dorme)].some(o => dist(o, eu) < HAB.ouveCao())) { f.espera = 6; som.em(f.x).late(); balao(f, 'Au! Au!', 1.6, 0); }
  }
  f.alvoLuta = alvo;
  if (alvo) {
    const d = dist(f, alvo), m = T.morde;
    if (f.cd <= 0 && (d < m.alc + 20 || (m.investe && d > 170 && d < 560))) comecaMordida(f, alvo);
    else if (f.recua > 0 || (f.cd > 0 && d < 140 && !T.grande)) {   // recua e rodeia, esperando a hora do próximo bote
      const a = angDe(f.x - alvo.x, f.y - alvo.y) + (f.lado = f.lado || (R() < 0.5 ? 1 : -1)) * 1.1;
      anda(f, Math.sin(a) * T.corre * 0.55, Math.cos(a) * T.corre * 0.55 * 0.78, dt, false);
      f.ang += clamp(difAng(f.ang, angDe(alvo.x - f.x, alvo.y - f.y)), -8 * dt, 8 * dt); f.dir = dirDe(f.ang);
    } else vai(alvo.x, alvo.y, d > 300 ? T.corre : T.corre * (T.grande ? 0.6 : 0.8));
  } else if (f === CAO && !f.dono && Math.hypot(eu.x - f.x, eu.y - f.y) < 240) {   // o cachorro de rua para e fica olhando quem chega
    anda(f, 0, 0, dt); f.ang += clamp(difAng(f.ang, angDe(eu.x - f.x, eu.y - f.y)), -6 * dt, 6 * dt); f.dir = dirDe(f.ang);
  } else if (f === CAO && f.dono) {
    if (f.modo === 'segue' && indoBeber(f, dt, T.anda * 1.9 * caoRitmo())) { /* no poço */ }
    else if (f.modo === 'segue') {
      const d = Math.hypot(eu.x - f.x, eu.y - f.y);
      if (d > Math.max(1500, VW * 0.65)) { f.x = eu.x - 60; f.y = eu.y + 30; }
      else if (d > 110 || COM.tapado(f, eu)) vai(...COM.guia(f, eu.x - Math.sin(eu.ang) * 70, eu.y - Math.cos(eu.ang) * 40, dt), (d > 320 || COM.foge() ? T.corre : eu.correndo ? T.corre * 0.9 : T.anda * 1.4) * caoRitmo());
      else anda(f, 0, 0, dt);
    } else anda(f, 0, 0, dt);
  } else if (f.carga || f.curral) passoCargaAnda(f, dt, vai);
  else if (f.ia === 'foge' && f.de) {
    const a = angDe(f.x - f.de.x, f.y - f.de.y);
    anda(f, Math.sin(a) * T.corre, Math.cos(a) * T.corre * 0.78, dt);
  } else if (T.carniceiro && f.ia !== 'volta' && (f.come || (f.come = carcacaPerto(f)))) {
    f.lado = f.lado || (R() < 0.5 ? 1 : -1);   // carniça: vai até ela e come
    const c = f.come;
    if (!G.carcacas.includes(c) || idadeC(c) > 4) f.come = null;
    else if (vai(c.x + (f.lado || 1) * (FERA[f.fera].grande ? 60 : 34), c.y + 6, T.anda * 1.5)) {
      f.ang += clamp(difAng(f.ang, angDe(c.x - f.x, c.y - f.y)), -6 * dt, 6 * dt); f.dir = dirDe(f.ang);
      c.comido += dt / 1440 * 8; f.comendo = (f.comendo || 0) + dt;
      if (naTela(f) && R() < dt * 0.8) som.em(f.x).mordida();
    }
  } else {   // à toa: anda devagar perto de casa (o bando junto)
    if (f.ia === 'volta' && vai(f.casa.x, f.casa.y, T.anda * 1.6)) { f.ia = 'ronda'; f.fugiu = false; }
    else if (f.ia !== 'volta') {
      if (!f.passeio || f.espera <= 0) { f.espera = entre(3, 8); f.passeio = R() < 0.6 ? { x: f.casa.x + entre(-260, 260), y: f.casa.y + entre(-160, 160) } : { x: f.x, y: f.y }; }
      vai(f.passeio.x, f.passeio.y, T.anda);
    }
    if (f.fera === 'hiena' && noite && R() < dt * 0.02 && Math.hypot(f.x - eu.x, f.y - eu.y) < 1600) som.em(f.x).risada();
  }
  move(f, dt);
}
function caiFera(o, por) {
  o.vida = 0; o.caido = true; o.acao = null; o.estado = 'livre'; o.vx = o.vy = 0; o.st = {};
  outroAlvo(o);
  if (o.carga) { o.caidoT = 30; o.ferido = Math.min(1, Math.max(o.ferido, 0.4) + 0.2); som.em(o.x).ganido(); if (o.dono) aviso(oBicho(o)[0].toUpperCase() + oBicho(o).slice(1) + ' caiu! Levanta quando a briga acabar.', 3); return; }
  if (o === CAO) { o.caidoT = 25; o.ferido = Math.min(1, Math.max(o.ferido, 0.45) + 0.2); som.em(o.x).ganido(); aviso('O Biscoito caiu! Ele levanta quando a briga acabar, mas vai precisar de cuidado.', 3); return; }
  VER.matou(o, por); o.presa = false; SOLO.matou(o);
  o.morto = true; o.morreuDia = G.dia; o.ia = 'morto'; o.alto = 0; o.some = false;
  som.em(o.x).ganido();
  setTimeout(() => { if (o.morto && !o.oculto) { deixaCarcaca(o); o.oculto = true; } }, 1500);   // o corpo fica e apodrece
  if (FERA[o.fera].grande) { G.lento = 0.9; cartaz(...(FERA[o.fera].caiu || ['A Couraça caiu', 'Poucos podem dizer isso.'])); mudaFama('moradores', 0.12); mudaFama('ferrugem', 0.06); }
  else if (Math.hypot(o.x - LUGAR.cidade.x, o.y - LUGAR.cidade.y) < 4000) mudaFama('moradores', 0.01);
  for (const [id, q] of FERA[o.fera].cai) setTimeout(() => largaChao(id, q, null, o.x + entre(-30, 30), o.y + entre(-6, 16)), 600);
  if (o.fera === 'couraca' && !G.lendas.presa && !G.noChao.some(c => c.it && c.it.lend === 'presa'))   // a lança do caçador, cravada nas placas
    G.noChao.push({ id: 'lanca', q: 1, x: o.x + 20, y: o.y + 10, it: novaLendaria('presa'), brilha: true }); setTimeout(() => { aviso('Cravada nas placas, uma lança de dente... a Presa da Ossada!', 4); }, 1400);
  if (por === eu || por?.nosso || por === CAO) setTimeout(() => joca_diz('derrubou', 0.4), 700);
}
// de manhã, os bichos mortos há dois dias voltam (outros, do mesmo bando)
function voltamFeras() {
  for (const f of FERAS) if (f.morto && !(f.fera in SOLO.UNICOS) && G.dia - f.morreuDia >= 2) Object.assign(f, { morto: false, caido: false, oculto: false, come: null, vida: 1, sangra: 0, equil: f.equilMax, x: f.casa.x, y: f.casa.y, ia: 'ronda', estado: 'livre', acao: null, st: {} });
  for (const f of FERAS) if (!f.caido && f.inimigo && f.ia !== 'ronda') f.ia = 'volta';
}
// ---------- v46: carcaças que apodrecem e atraem carniceiros ----------
// Quem morre fica no chão. No 1º dia está fresco; no 2º esverdeia e junta mosca; do 2º ao 4º escurece e o osso aparece;
// até o 7º sobra só a ossada, depois some. Enquanto cheira (meio dia a três dias e meio), urubus rodam no céu em cima,
// e hienas, raposas e fuçadores que passam perto vêm comer (o que come faz a carcaça "envelhecer" mais rápido).
const agoraDia = () => G.dia + G.min / 1440;
const idadeC = c => agoraDia() - c.t0 + c.comido;
const cheira = c => { const i = idadeC(c); return i > 0.5 && i < 3.5 && !c.sub; };
// quem morreu e vai sair do mundo (dia novo, outro dono do lugar, save carregado) sempre deixa o corpo
function deixaCorpo(b) {
  if (b.caido && b.morreuT != null) b.trocou = true;
  if (b.caido && b.morreuT != null && !b.oculto && !b.carregado && !b.procurado && b.grupo !== 'cascos') deixaCarcaca(b, b.morreuT);
  b.morreuT = null;
}
function deixaCarcaca(o, t0 = agoraDia()) {
  if (!G.carcacas) G.carcacas = [];
  const roupa = o.roupa || (o.corpo && !o.fera ? trocasDaRoupa(o.corpo) : {});
  G.carcacas.push({ x: Math.round(o.x), y: Math.round(o.y), folha: o.folha, roupa, t0, comido: 0, sub: !!o.sub, fera: o.fera || null, ...(o.arte ? { arte: o.arte } : {}) });
  if (G.carcacas.length > 40) G.carcacas.shift();
}
function carcacaPerto(f) {   // o faro do carniceiro: olha de tempos em tempos
  f.faroT = (f.faroT || R() * 2) - 1 / 60;
  if (f.faroT > 0) return null;
  f.faroT = 2;
  let melhor = null, md = 2600;
  for (const c of G.carcacas || []) {
    if (!cheira(c) && idadeC(c) > 0.5 || idadeC(c) > 4 || c.sub) continue;
    if (Math.hypot(c.x - f.casa.x, c.y - f.casa.y) > 3500) continue;
    const d = dist(f, c); if (d < md) { md = d; melhor = c; }
  }
  return melhor;
}
function passoCarcacas() { if (G.carcacas && G.carcacas.length) G.carcacas = G.carcacas.filter(c => idadeC(c) < 7); }
const CACHE_PODRE = {};
function quadroPodre(c, fase) {   // o quadro "caído" da folha, já tingido para a fase (feito uma vez por roupa e fase)
  const nomeA = c.arte || (c.fera in ARTE.BICHOS ? c.fera : null), A = nomeA ? ARTE.pede(nomeA, performance.now() / 1000) : null, kA = A && ARTE.quadro(A, 'caido', 0), d = kA ? A.d : 1;
  const F = kA && c.fera ? { ...FOLHA[c.folha], fw: A.info.quadro[0], fh: A.info.quadro[1], ox: A.ox / d, oy: A.oy / d } : FOLHA[c.folha], chave = (kA ? nomeA : c.folha + JSON.stringify(c.roupa)) + fase;
  if (CACHE_PODRE[chave]) return CACHE_PODRE[chave];
  if (!kA && (nomeA && !A && !ARTE.falhou(nomeA) || F.img === VAZIO)) return null;   // o desenho ainda está chegando
  const cv = document.createElement('canvas'); cv.width = F.fw * d; cv.height = F.fh * d;
  const gg = cv.getContext('2d');
  gg.filter = ['none', 'sepia(.4) hue-rotate(35deg) saturate(.75) brightness(.82)', 'sepia(.6) saturate(.45) brightness(.55)'][fase];
  if (kA) gg.drawImage(kA.img || A.img, kA[0], kA[1], kA[2], kA[3], F.ox * d + kA[4] - A.ox, F.oy * d + kA[5] - A.oy, kA[2], kA[3]);
  else { const q = quadroComRoupa(c.folha, c.roupa || {}, F.col.caido, 0); gg.drawImage(q.img, q.x, q.y, F.fw, F.fh, 0, 0, F.fw, F.fh); }
  cv.F = F;
  return (CACHE_PODRE[chave] = cv);
}
// onde o corpo caído ocupa o quadro de cada folha antiga (x, y, largura, altura): medido fora do jogo, para a ossada ter o tamanho certo sem abrir a folha
const CAIXA_CAIDO = {cao: [41, 63, 70, 42], hiena: [44, 74, 85, 50], couraca: [77, 115, 217, 144], escamado: [31, 57, 102, 122], andarilho: [31, 57, 102, 101], zuleica: [0, 0, 160, 200], celeste: [0, 0, 160, 200], bandido: [31, 57, 102, 101], raposa: [42, 55, 63, 42], fucador: [56, 71, 94, 62], corcunda: [41, 152, 183, 76], garapa: [79, 54, 65, 92], casco: [31, 55, 102, 103]};
const caixaCaido = nome => CAIXA_CAIDO[nome] || CAIXA_CAIDO.hiena;
function desenhaCarcaca(c) {
  const F = FOLHA[c.folha]; if (!F) return;
  const i = idadeC(c), x = Math.round(c.x), y = Math.round(c.y), grande = c.fera && FERA[c.fera] && FERA[c.fera].grande, gente = !c.fera;
  if (i < 4) {
    sombra(x, y - 1, grande ? 70 : 36, 6);
    g.globalAlpha = i < 2 ? 1 : 1 - (i - 2) / 2 * 0.8;
    const cv = quadroPodre(c, i < 1 ? 0 : i < 2 ? 1 : 2), P = cv && cv.F; if (cv) g.drawImage(cv, x - P.ox, y - P.oy, P.fw, P.fh);
    g.globalAlpha = 1;
  }
  if (i > 1.6) {   // a ossada, do tamanho do corpo que estava ali
    const bb = caixaCaido(c.folha), a = 0.85 * clamp(Math.min(1, (i - 1.6) / 1.2) * (i > 6 ? 7 - i : 1), 0, 1);
    g.globalAlpha = a;
    const osso = (x1, y1, w, h) => { g.fillStyle = '#86785f'; g.fillRect(x1 + 1, y1 + 1, w, h); g.fillStyle = '#cfc2a4'; g.fillRect(x1, y1, w, h); };
    const X0 = x - F.ox + bb[0], Y0 = y - F.oy + bb[1], BW = bb[2], BH = bb[3];
    if (gente) {   // deitado de costas: cabeça em cima, pés embaixo
      const cx = Math.round(X0 + BW / 2), u = BH / 100 * 0.78, Y = k => Math.round(Y0 + BH * 0.1 + k * u);
      osso(cx - Math.round(7 * u), Y(2), Math.round(14 * u), Math.round(13 * u));   // crânio
      g.fillStyle = '#2c2219'; g.fillRect(cx - Math.round(4 * u), Y(7), Math.max(2, Math.round(3 * u)), Math.max(2, Math.round(3 * u))); g.fillRect(cx + Math.round(1 * u), Y(7), Math.max(2, Math.round(3 * u)), Math.max(2, Math.round(3 * u)));
      osso(cx - 1, Y(16), 2, Math.round(36 * u));   // espinha
      for (let k = 0; k < 5; k++) { const w = Math.round((11 - Math.abs(k - 1.5) * 1.5) * u); osso(cx - w, Y(20 + k * 5), w * 2 + 1, 2); }   // costelas
      for (let k = 0; k < 7; k++) { osso(cx - Math.round((13 + k * 2.2) * u), Y(20 + k * 3.4), 2, 2); osso(cx + Math.round((12 + k * 2.4) * u), Y(19 + k * 3), 2, 2); }   // braços caídos ao lado
      osso(cx + Math.round(26 * u), Y(44), Math.round(5 * u), 2);   // a mão espalhada
      osso(cx - Math.round(8 * u), Y(52), Math.round(16 * u), Math.round(5 * u));   // bacia
      osso(cx - Math.round(7 * u), Y(58), 2, Math.round(30 * u)); osso(cx + Math.round(5 * u), Y(58), 2, Math.round(26 * u)); osso(cx + Math.round(9 * u), Y(90), Math.round(4 * u), 2);   // pernas (um pé foi levado)
    } else {   // bicho deitado de lado: cabeça à direita
      const yb = Math.round(Y0 + BH * 0.45), L = Math.round(BW * 0.72), x0 = Math.round(X0 + BW * 0.08), cr = Math.max(5, Math.round(BH * 0.22));
      osso(x0, yb, L, 2);
      for (let k = Math.round(L * 0.25); k < L * 0.75; k += 4) osso(x0 + k, yb - Math.round(BH * 0.16), 1, Math.round(BH * 0.34));
      for (const f of [0.2, 0.8]) osso(x0 + Math.round(L * f), yb + 2, 2, Math.round(BH * 0.3));
      osso(x0 + L, yb - Math.round(cr / 2), Math.round(cr * 1.5), cr);
      g.fillStyle = '#2c2219'; g.fillRect(x0 + L + Math.round(cr * 0.6), yb - 1, 2, 2);
    }
    g.globalAlpha = 1;
  }
  if (i > 0.6 && i < 3.8) {   // moscas
    g.fillStyle = '#1a140e';
    for (let k = 0; k < 5; k++) { const a = G.t * (3 + k) + k * 1.7; g.fillRect(x + Math.round(Math.sin(a) * (10 + k * 4)), y - 26 + Math.round(Math.cos(a * 1.3) * 8 - k * 3), 2, 1); }
  }
}
function desenhaUrubus(ox, oy) {   // as sombras no chão e os urubus rodando alto em cima da carniça
  for (const c of G.carcacas || []) {
    if (!cheira(c) || !!c.sub !== !!eu.sub) continue;
    if (c.x < ox - 600 || c.x > ox + VW + 600 || c.y < oy - 300 || c.y > oy + VH + 600) continue;
    const n = idadeC(c) < 1.2 ? 2 : 3;
    for (let k = 0; k < n; k++) {
      const a = G.t * (0.35 + k * 0.07) + k * 2.1 + c.x * 0.01, r = 90 + k * 40;
      const bx = Math.round(c.x + Math.cos(a) * r), by = Math.round(c.y - 300 + Math.sin(a) * r * 0.45), bat = Math.sin(G.t * 4 + k) > 0.6 ? 2 : 0;
      g.fillStyle = 'rgba(30,20,12,.18)'; g.fillRect(Math.round(c.x + Math.cos(a) * r) - 9, Math.round(c.y + Math.sin(a) * r * 0.45) - 2, 18, 3);
      g.fillStyle = '#21180f';
      g.fillRect(bx - 2, by - 1, 5, 3);
      for (let w = 1; w <= 9; w++) { const dy = Math.round(w * 0.35) - bat * (w > 5 ? 1 : 0); g.fillRect(bx - 2 - w, by - dy, 1, 1 + (w < 6 ? 1 : 0)); g.fillRect(bx + 2 + w, by - dy, 1, 1 + (w < 6 ? 1 : 0)); }
    }
  }
}
function falaCao() {
  const corpo = eu.corpo, carnes = ['carneBichoAssada', 'carneAssada', 'carne', 'espeto', 'carneBicho', 'carneCrua'], tem1 = carnes.find(id => conta(corpo.grade, id) > 0);
  if (!CAO.dono) {
    if (!tem1) { som.em(CAO.x).late(); aviso('O cachorro cheira sua mão, vê que está vazia e deita de novo.', 3); return; }
    tira(corpo.grade, tem1, 1); som.come(); CAO.confia++;
    if (CAO.confia >= 2) { aprende('biscoito'); CAO.dono = true; CAO.modo = 'segue'; som.missao(); aviso('O cachorro abana o rabo e vem atrás de você. Na coleira: Biscoito.', 4.5); balao(CAO, 'Au!', 1.6, 0); }
    else aviso('O cachorro come num bocado só e fica te olhando. Mais um pedaço e ele vem junto.', 3.5);
    return;
  }
  escolhas('Biscoito', [
    CAO.modo === 'segue' ? { txt: 'Fica aqui', f: () => { CAO.modo = 'fica'; aviso('O Biscoito senta e fica olhando você ir.', 2.5); } }
      : { txt: 'Vem comigo', f: () => { CAO.modo = 'segue'; som.em(CAO.x).late(); } },
    tem1 && (CAO.fome > 0.25 || CAO.vida < 0.9) && { txt: 'Dar carne', f: () => { tira(corpo.grade, tem1, 1); CAO.fome = Math.max(0, CAO.fome - 0.7); CAO.vida = Math.min(1, CAO.vida + 0.4); som.come(); balao(CAO, 'Au!', 1.2, 0); } },
    !tem1 && ['pao', 'tamaras'].some(id => conta(corpo.grade, id)) && CAO.fome > 0.4 && { txt: 'Dar pão (enche pouco)', f: () => { tira(corpo.grade, conta(corpo.grade, 'pao') ? 'pao' : 'tamaras', 1); CAO.fome = Math.max(0, CAO.fome - 0.3); som.come(); } },
    corpo.agua > 0 && CAO.sede > 0.25 && { txt: 'Dar água do cantil', f: () => { corpo.agua--; CAO.sede = 0; som.bebe(); balao(CAO, 'Slurp', 1.2, 0); } },
    CAO.ferido > 0.15 && conta(corpo.grade, 'trapos') > 0 && { txt: 'Enfaixar a pata (trapos)', f: () => { tira(corpo.grade, 'trapos', 1); CAO.ferido = Math.max(0, CAO.ferido - 0.5); som.enfaixa(); aviso('O Biscoito lambe a faixa, mas deixa ficar.', 2.5); } },
    { txt: 'Fazer carinho', f: () => { balao(CAO, 'Au!', 1.4, 0); aviso('O Biscoito encosta a cabeça na sua perna.' + (estadoCao() ? ' Ele está ' + estadoCao() + '.' : ''), 2.5); } },
  ]);
}
function estadoCao() {
  return [CAO.fome > 0.7 ? 'com fome' : '', CAO.sede > 0.7 ? 'com sede' : '', CAO.ferido > 0.5 ? 'machucado' : CAO.ferido > 0.15 ? 'mancando' : ''].filter(Boolean).join(', ').replace(/, ([^,]*)$/, ' e $1');
}

// ---------- gente andando pelas ruas do Ponto Final (dão volume à cidade; de noite vão para casa) ----------
const ESQUINAS = [[7900, 3600], [7900, 4380], [7000, 3600], [7000, 4380], [7000, 5150], [8400, 5150], [9800, 3600], [9800, 4380], [9800, 5150], [8400, 4560]].map(([x, y]) => estica(x, y));
const ROUPAS_PASSANTE = [
  { camisa: ['#8a6a4a', 1], cabelo: ['#2a1e16', 1] }, { camisa: ['#4e6a5a', 1], cabelo: ['#3a2a1a', 1] }, { camisa: ['#a8743a', 1], cabelo: ['#1a1410', 1] },
  { camisa: ['#6a4a6a', 1], cabelo: ['#5a3a22', 1] }, { camisa: ['#c8b894', 1], cabelo: ['#8e8a84', 1] }, { camisa: ['#3e5a7a', 1] }, { camisa: ['#9a4e36', 1] }, { camisa: ['#5c6a58', 1] },
];
const FOLHAS_PASSANTE = ['andarilho', 'zuleica', 'celeste', 'andarilho', 'escamado', 'zuleica', 'andarilho', 'escamado'];
const passantes = FOLHAS_PASSANTE.map((f, i) => {
  const [x, y] = ESQUINAS[(i * 5) % ESQUINAS.length];
  return npc('Morador', f, x + entre(-30, 30), y + entre(-20, 20), { usa: 'cidadao', id: 'passante', alcance: 90, roupa: ROUPAS_PASSANTE[i], passante: true, alvo: null, espera: R() * 5, n: i,
    ...(i % 3 === 0 ? { corpo: chapeu(['chapeu', 'turbante', 'lenco'][i % 3 === 0 ? (i / 3) % 3 : 0]) } : {}) });
});
cidadaos.push(...passantes); gente.push(...passantes);
// ---------- Lote 5: gente que cruza o deserto (caravana, mascate, peregrino) e as fogueiras deles à noite ----------
// Uma viagem por vez: o grupo aparece longe, cruza o mapa passando a uma boa distância de você e some do outro lado.
// De noite eles levam lampiões e, entre as nove e as cinco, acampam com uma fogueira que se vê de longe.
// O rastro deles fica na areia por um dia (G.rastros, o vento da tempestade apaga). Nada disso vai no save.
LOJAS.mascate = { nome: 'O fardo do mascate', vende: ['pao', 'tamaras', 'trapos', 'tala', 'flecha', 'cantil', 'lenco', 'pederneira', 'mapaRabisco'] };
const VIAJ_ROUPA = {
  caravana: { camisa: ['#b8864a', 1], cabelo: ['#2a1e16', 1], camo1: ['#6a5034', 1], camo2: ['#7a5e3e', 1], camo3: ['#54402a', 1], camo4: ['#62482e', 1], mochila: ['#5a3e22', 1] },
  mascate: { camisa: ['#7a3a5a', 1], cabelo: ['#1a1410', 1], camo1: ['#4a3a2c', 1], camo2: ['#58463a', 1], camo3: ['#3a2c22', 1], camo4: ['#463628', 1], mochila: ['#8a6a3a', 1] },
  peregrino: { camisa: ['#d8d0bc', 1], cabelo: ['#8e8a84', 1], camo1: ['#b8ae96', 1], camo2: ['#c6bca4', 1], camo3: ['#a49a82', 1], camo4: ['#b2a88e', 1], mochila: ['#8a7a5a', 1] },
};
const viajantes = [
  npc('Mestre de caravana', 'andarilho', 0, 0, { usa: 'cidadao', id: 'caravana', alcance: 120, roupa: VIAJ_ROUPA.caravana, corpo: chapeu('turbante'), viajante: 'caravana', oculto: true }),
  npc('Caravaneira', 'zuleica', 0, 0, { usa: 'cidadao', id: 'caravaneiro', alcance: 100, roupa: { ...VIAJ_ROUPA.caravana, camisa: ['#9a6a3a', 1] }, corpo: chapeu('lenco'), viajante: 'caravana', oculto: true }),
  npc('Caravaneiro', 'escamado', 0, 0, { usa: 'cidadao', id: 'caravaneiro', alcance: 100, roupa: { ...VIAJ_ROUPA.caravana, camisa: ['#c8a46a', 1] }, viajante: 'caravana', oculto: true }),
  npc('Mascate', 'andarilho', 0, 0, { usa: 'cidadao', id: 'mascate', alcance: 120, roupa: VIAJ_ROUPA.mascate, corpo: chapeu('chapeu'), viajante: 'mascate', oculto: true }),
  npc('Peregrino', 'andarilho', 0, 0, { usa: 'cidadao', id: 'peregrino', alcance: 120, roupa: VIAJ_ROUPA.peregrino, corpo: chapeu('lenco'), viajante: 'peregrino', oculto: true }),
];
cidadaos.push(...viajantes); gente.push(...viajantes);
// v49: a Odete, do armazém da Guilda das Caravanas (vende os bichos de carga e o que uma caravana precisa)
const odete = cid('odete', 'Odete da Guilda', 'zuleica', LUGAR.guilda.x + 160, LUGAR.guilda.y - 170, { alcance: 150, loja: 'guilda',
  roupa: { camisa: ['#2e4a6e', 1], cabelo: ['#2a1a12', 1], camo1: ['#5a4a36', 1], camo2: ['#685642', 1], camo3: ['#463a2a', 1], camo4: ['#544634', 1] }, corpo: chapeu('chapeu') });
odete.arte = 'odete';
cidadaos.push(odete); gente.push(odete);
// v56: a Vila na Pedra, o Mosteiro e Os de Baixo (povo.js)
const POVO = criaPovo({ caravana: (loja, volta) => COMC.opcoes(LUGAR_DA_LOJA[loja], volta), daAgua: l => VAZ.daAgua(l), G, eu, dist, R, entre, cid, abreFala, escolhas, som, balao, aviso, prosa, da: id => { if (guarda(eu.corpo.grade, id, 1)) largaChao(id, 1); }, abreLoja: q => abreLoja(q), dormir: s => dormir(s), passaHoras: h => passaTempo(h * 60), hora, naTela, anda, move, tira, conta, torre: () => venta(), arca: () => ARC });
cidadaos.push(...POVO.l); gente.push(...POVO.l);
// v56: os Cânions (canions.js): eco, pedra solta e o ninho
const TEM = criaTempera({ G, eu, som, aviso, abreFala, escolhas, R, dist, conta, tira, diz: (id, n) => BAS.diz(id, n), passaTempo: m => trabalhou(m), aprende: (h, v) => treina(h, v), sabe: (h, n) => sabe(h, n), lembra: t => DES.lembra(t), anel: (...a) => anel(...a),
  contra: at => (at === eu || at.nosso || at.amigo || at.contratado ? [...bandidos.filter(b => b.ia === 'luta'), ...FERAS.filter(f => f.ia === 'luta')] : [eu, ...amigos()]), grande: q => !!(q.fera && FERA[q.fera].grande) });   // a têmpera das armas (tempera.js)
const CAN = criaCanions({ escolhas, lembra: t => DES.lembra(t), tiraOvo: () => tira(eu.corpo.grade, 'ovoMae', 1), G, eu, dist, R, entre, som, naTela, aviso, chuta, IMG, feras: FERAS, pecas: M.terras.todas, ecoa: v => ecoa(Math.max(v, IMS.ecoDaqui())),
  lutadores: () => [eu, ...amigos(), ...bandidos, ...FERAS].filter(o => Math.abs(o.x - eu.x) < 1500), temOvo: () => conta(eu.corpo.grade, 'ovoMae') > 0,
  guardaOvo: () => !guarda(eu.corpo.grade, 'ovoMae', 1),
  fere: (o, d) => { if (o === eu) { eu.furtivo = 0; machuca('cabeca', 0.18); } o.vida -= d; o.piscaT = 0.2; if (o.vida <= 0) derruba(o, null); } });
// v54: as Estradas (as três caravanas da Guilda, os destroços e as patrulhas) moram em estradas.js
const EST = criaEstradas({ fato: (...a) => PRO.fato(...a), deixaCorpo: b => deixaCorpo(b), aoChegar: id => DIN.chegou(id), aoPerder: id => DIN.perdeu(id), aoEntregar: l => DIN.caravana(l), G, eu, bandidos, cidadaos, gente, dist, som, aviso, balao, mudaFama, abreFala, escolhas, R, entre, chapeu, cid, fera, sorteia, anda, move, angDe, dirDe, naTela, agoraMin: () => G.dia * 1440 + G.min, agoraDia, trilhaAte, largaChao, dormir, raca, boato: () => boato(),
  patrulhaF, acampamento: LUGAR.acampamento, armado: () => { const a = armaDe(eu); return !!(a && eu.corpo.eq.arma1); }, amigosDeBriga: () => amigos().filter(a => !a.carga && dist(a, eu) < 700).reduce((n, a) => n + (a === CAO ? 0.5 : 1), 0) });
// v55: o mundo que muda (quem manda em cada lugar, quem volta, quem lembra de você) mora em donos.js
const DON = criaDonos({ deixaCorpo: b => deixaCorpo(b), G, eu, M, bandidos, cidadaos, gente, dist, R, entre, som, balao, abreFala, escolhas, cid, npc, chapeu, corpoDeGuarda, ROUPA_FERRUGEM, sorteia, naTela, hora, agoraDia, lugarAberto, largaChao, deixaCarcaca, dormir,
  escapou: b => RIV.escapou(b), falaPoupado: () => RIV.falaPoupado(), ergue: EST.ergue, lendaria: novaLendaria, armaDe0: b => BANDIDOS[b.n].arma, jocaPreso: () => joca.preso });
const poeirinha = (x, y, n) => { for (let i = 0; i < n; i++) G.poeira.push({ x: x + entre(-14, 14), y: y - 2, vx: entre(-60, 60), vy: entre(-70, -10), t: 0, v: entre(0.35, 0.7), tam: 2 + (R() * 2 | 0), c: AREIA[3] }); };
// quem anda com você: peso, fôlego e passo iguais aos seus (companhia.js)
const FER = criaFeridas({ G, eu, joca, R, HEROI, ARTE, aviso, balao, clamp, maquina: o => ehMaquina(o), naTela: o => naTela(o) && !!o.sub === !!eu.sub, camadas: o => (o === eu ? corpoEu() : o.camada || null), faisca: (...a) => faisca(...a) });
const corpoDele = joca => criaJoca({ G, eu, joca, som, aviso, balao, dist, clamp, FER, HAB, R, naTela: o => naTela(o) && !!o.sub === !!eu.sub, temFonte: j => temFonte(j), vazio: j => VAZ.sede(j), barril: j => VAZ.deBeber(j), calor: () => !joca.sub && hora() >= 10 && hora() < 16, noite: () => ehNoite(), aoFogo: o => M.fogos.some(f => f && f.fogo !== false && dist(f, o) < (f.r || 260)), briga: () => [...bandidos, ...ferasBravas()].some(o => !o.caido && o.ia === 'luta' && dist(o, joca) < 700),
  aguas: () => [...AGUAS.map(k => LUGAR[k]), ...AGUAS_NOVAS()], redesenha: () => { if (PN.aberto && PN.quem === joca.nosso) desenhaPainel(); } });
for (const j of NOSSOS) j.J = corpoDele(j);
const JOC = joca.J, dosDois = f => { for (const j of NOSSOS) f(j.J); }, malDeles = () => NOSSOS.reduce((s, j) => s + j.J.mal(), 0);
const COM = criaCompanhia({ coisas: () => M.coisas, kg: j => MEMB.kg(j), perna: j => FER.passo(j) * MEMB.passo(j) * (j.nosso ? j.J.ritmo() : 1), podeCorrer: j => !(j.ferida && j.ferida.pernas >= 0.75) && MEMB.corre(j), G, eu, nossos: NOSSOS, dist, balao, naTela: o => naTela(o) && !!o.sub === !!eu.sub, merc: () => merc(), nivel: (j, k) => HAB.deles(j, k), um: l => l[R() * l.length | 0], briga: () => [...bandidos, ...ferasBravas()].some(o => !o.caido && !o.oculto && o.ia === 'luta' && !!o.sub === !!eu.sub && dist(o, eu) < 800) });
// perder um braço ou uma perna, e a peça que vai no lugar (membros.js)
MEMB = criaMembros({ G, eu, nossos: NOSSOS, R, dist, som, aviso, balao, clamp, FER, maquina: o => ehMaquina(o), largaChao: (...a) => largaChao(...a), ligado: () => OPC.membros !== false, bichoGrande: por => !!(FERA[por.fera] && FERA[por.fera].grande),
  curaGrave: k => DES.cura(k), grave: k => !!G.dest.grave[k], lembra: t => DES.lembra(t), botaoConstruir: () => (E.usaPad ? 'segure ' : 'tecla ') + tecla('B', 'Select') + ', menu Construir', galhoPerto: raio => !eu.sub && M.coisas.some(c => c.usa === 'galho' && !c.oculto && c.galhoDia !== G.dia && dist(c, eu) < raio) || G.noChao.some(c => (c.id === 'ossoLongo' || c.id === 'lenha' && c.q > 1) && dist(c, eu) < raio),
  barra: (x, y) => M.terras.barra(x, y), segue: o => !o.preso && !o.foi && !o.caido && o.modo === 'segue' && !!o.sub === !!eu.sub, sabe: (...a) => sabe(...a), evento: () => comecaEvento('membro'), ocupado: () => !!(G.fala || G.menu || PN.aberto || G.semMao || eu.carrega || DES.preso()), briga: () => [...bandidos, ...ferasBravas()].some(o => !o.caido && !o.oculto && o.ia === 'luta' && !!o.sub === !!eu.sub && dist(o, eu) < 700),
  umDia: () => DIA_S, chove: o => !o.sub && VER.chove() > 0.2, gesto: (dur, fim) => { if (PN.aberto) fechaPainel(); if (gesto('bebe', fim, dur)) eu.acao.toca = 'enfaixa'; else som.nao(); }, mudou: () => { if (PN.aberto) desenhaPainel(); }, barulho: (...a) => barulho(...a),
  naBancada: () => M.coisas.some(c => c.usa === 'bancadaCasa' && !c.oculto && dist(c, eu) < 240) || !!(G.base && G.base.b && G.base.b.pecas.some(p => p.t === 'bancada' && !(p.falta > 0) && dist(p, eu) < 260)),
  estradaPerto: raio => pertoDaEstrada(eu.x, eu.y, raio), socorro: () => socorro(), empurra: p => empurra(p, M.coisas, []), passoDele: c => COM.passo(c), folha: (q, quem) => (q === 'rasteja' ? HEROI.rasteja(quem) : HEROI.ferido(q, quem)), extenso: n => extensoF(n), escolhas: (...a) => escolhas(...a), abreFala: (...a) => abreFala(...a), passaHoras: h => passaTempo(h * 60),
  podeDever: () => !DIN.D().divida, deve: n => DIN.deve(n), hora: () => hora(), cargas: () => CARGAS });
G.membro = MEMB;   // quem mora em outro arquivo pergunta por aqui
// gritou perto de uma estrada: quem passa por lá vem ver (o mascate; se já há alguém viajando, ninguém mais escuta)
function socorro() {
  if (VIAGEM.tipo || eu.sub) return void setTimeout(() => { if (!G.evento) aviso('Longe, alguém responde. Não vem ninguém.', 3); }, 3000);
  Object.assign(VIAGEM, { tipo: 'mascate', acampa: null, paciencia: 14, perguntou: 0, fogoVisto: false });
  const a = R() * 6.283, ux = Math.cos(a), uy = Math.sin(a) * 0.7;
  VIAGEM.de = { x: clamp(eu.x - ux * 1100, 700, MW - 700), y: clamp(eu.y - uy * 1100, 700, MH - 700) }; VIAGEM.para = { x: clamp(eu.x + ux * 2600, 700, MW - 700), y: clamp(eu.y + uy * 2600, 700, MH - 700) };
  grupoDe('mascate').forEach((v, i) => Object.assign(v, { oculto: false, sub: false, x: VIAGEM.de.x - ux * i * 70, y: VIAGEM.de.y - uy * i * 70 + 25 * i, fila: i, vx: 0, vy: 0, estado: 'livre' }));
  setTimeout(() => { if (!G.evento && MEMB.semPerna(eu)) aviso('Uma voz responde, lá da estrada. Alguém vem vindo.', 3.5); }, 2500);
}
// os gestos de cavar moram em cavar.js
const CAV = criaCavar({ G, eu, HEROI, som, entre, folha: folhaNova, areia: () => (noBranco(eu.x, eu.y) && !eu.sub ? SAL : AREIA)[2 + (R() * 3 | 0)] });
// carregar alguém nas costas mora em carrega.js
const CAR = criaCarrega({ naoDa: () => (MEMB.semBraco(eu) ? 'Com um braço só não dá para levantar ninguém.' : MEMB.semPerna(eu) ? 'Mal dá para levar você.' : ''), G, eu, som, aviso, balao, ARTE, HEROI, clamp, dist, angDe, dirDe, recebedores: () => recebedores(), entrega: (b, gd) => entregaProcurado(b, gd), acordou: b => CAT.acordouNasCostas(b) || soltaCarregado(true), ficha: b => CAT.fichaDe(b), falta: b => CAT.falta(b), doOmbro: b => CAT.doOmbro(b), nomeDe: b => CAT.quem(CAT.fichaDe(b)),
  poeira: (x, y, n) => { for (let i = 0; i < n; i++) G.poeira.push({ x: x + entre(-30, 30), y: y + entre(-4, 6), vx: entre(-40, 40), vy: entre(-26, -6), t: 0, v: entre(0.4, 0.8), tam: 1 + (R() * 3 | 0), c: AREIA[3 + (R() < 0.5 ? 1 : 0)] }); } });
// v57: o dinheiro (caixa das lojas, cofre, caravana, banca, empréstimo, remendo) mora em dinheiro.js
const DIN = criaDinheiro({ semTaxa: () => FAC.e('guilda'), fato: (...a) => PRO.fato(...a), temTinta: () => conta(eu.corpo.grade, 'tintaAzul') > 0, tinge: (q, v) => UTI.tinge(q, v), G, eu, dist, som, aviso, balao, abreFala, escolhas, R, naTela, lugarAberto, passaTempo, extenso: n => extensoF(n), mudouRoupa: () => vesteEu(), agoraMin: () => G.dia * 1440 + G.min,
  serGrade: g => serGrade(g), desGrade: x => desGrade(x), abreGrade: (nome, grade) => abrePainel(ctxPainel, 'inventario', { nome, grade, bau: true }), painel: () => PN.aberto,
  caravanas: () => EST.CARA.map(c => ({ id: c.q.id, nome: c.q.nome, perdida: EST.est(c).est === 'perdida' })), cobradores: () => EST.ladroes, ergue: EST.ergue, sai: DON.sai, podeVir: () => DON.podeVir(), boatoBom });
// v68b: o que os mapas e os boatos vendem. Lugar visto de longe, pela beirada, já é lugar conhecido; e mapa bom é o que leva para longe.
const vistoEm = (x, y) => !!G.visto[Math.floor(y / CEL) * GW + Math.floor(x / CEL)];
const conhecido = (l, r = 900) => { for (let dy = -r; dy <= r; dy += CEL) for (let dx = -r; dx <= r; dx += CEL) { const x = l.x + dx, y = l.y + dy; if (x >= 0 && y >= 0 && x < MW && y < MH && dx * dx + dy * dy <= r * r && vistoEm(x, y)) return true; } return false; };
const lugaresNovos = () => Object.entries(LUGAR).filter(([id, l]) => id !== 'tuneis' && l.nome && l.x < MW && l.y < MH && !conhecido(l)).map(([, l]) => l);
const veiosNovos = () => M.veios.filter(v => v.x < MW && v.y < MH && !v.sub && !vistoEm(v.x, v.y));
const RUMOS = ['a leste', 'a sudeste', 'ao sul', 'a sudoeste', 'a oeste', 'a noroeste', 'ao norte', 'a nordeste'], rumoDe = (p, de = eu) => RUMOS[(Math.round(Math.atan2(p.y - de.y, p.x - de.x) * 4 / Math.PI) + 8) % 8];
const CART = criaCartas({ lugar: id => LUGAR[id], aguas: () => [...AGUAS, 'arca', 'forte'].map(k => LUGAR[k]).concat(PARADAS.map(([x, y]) => ({ x, y })), LAGO, LUGAR.vilapedra, LUGAR.mosteiro), feras: () => FERAS.filter(f => f.inimigo && f.casa && !f.sub).map(f => f.casa), G, R, BRANCO: BRANCO2, rumo: p => rumoDe(p), vista: o => { let n = 0, v = 0; for (let j = -4; j <= 4; j++) for (let i = -4; i <= 4; i++) if (i * i + j * j <= 17) { n++; if (vistoEm(o.x + i * o.rx / 4.4, o.y + j * o.ry / 4.4)) v++; } return v / n; },
  cofre: () => { const l = REGIOES.filter(r => r.id !== 'dunas' && dist(r, eu) > 45000); for (let k = 0; k < 8; k++) { const r = l[R() * l.length | 0], p = lugarAberto(r, 5000, 12000); if (!p || vistoEm(p.x, p.y)) continue; const a = poeAchado('cofre', p); Object.assign(a, { rico: 1, marcado: true }); return a; } return null; } });
const temMapa = id => CART.tem(id) ?? (id === 'mapaRabisco' ? lugaresNovos().length > 0 : id === 'mapaGarimpo' ? veiosNovos().length > 0 : true);
function longeDe(l, de, min, n = 12) {   // sorteia entre os que valem a viagem (e só fica com os de perto se não sobrou outro)
  const o = l.slice().sort((a, b) => dist(a, de) - dist(b, de)), bons = o.filter(p => dist(p, de) >= min).slice(0, n), t = bons.length ? bons : o.slice(-n);
  return t[R() * t.length | 0] || null;
}
function leMapa(id, de) {
  if (CART.tem(id) !== null) return CART.le(id, de);
  let achou = '';
  if (id === 'mapaRabisco') {
    const l = longeDe(lugaresNovos(), eu, 8000);
    if (l) { descobre(G.visto, l.x, l.y, 700); achou = 'O carvão marca um lugar: ' + l.nome + '. Já está no seu mapa.'; }
    return achou;
  }
  const v = longeDe(veiosNovos(), eu, 6500), vs = v ? veiosNovos().filter(o => dist(o, v) < 2400).sort((a, b) => dist(a, v) - dist(b, v)).slice(0, 6) : [];
  for (const o of vs) descobre(G.visto, o.x, o.y, 180);
  if (vs.length) achou = 'As cruzes de tinta marcam ' + (vs.length === 1 ? 'um veio' : vs.length + ' veios') + ' que você ainda não tinha visto. Estão no seu mapa.';
  const cf = cofrePerto();
  if (cf) { cf.marcado = true; descobre(G.visto, cf.x, cf.y, 220); achou = (achou ? achou + ' ' : '') + 'E num canto, um X vermelho: "cofre". Está no seu mapa.'; }
  return achou;
}
// o boato que custa: um lugar ou um veio de riqueza que você ainda não viu, riscado no mapa pela Tonha
function boatoBom() {
  const PF = LUGAR.cidade;
  const rumo = p => { const a = Math.atan2(p.y - PF.y, p.x - PF.x) * 4 / Math.PI; return ['a leste', 'a sudeste', 'ao sul', 'a sudoeste', 'a oeste', 'a noroeste', 'ao norte', 'a nordeste'][(Math.round(a) + 8) % 8]; };
  const longe = p => { const d = Math.hypot(p.x - PF.x, p.y - PF.y); return d < 12000 ? 'Dá para ir e voltar no mesmo dia.' : d < 35000 ? 'Leva água para dois dias.' : 'É longe. Gente boa foi e não voltou.'; };
  const lug = lugaresNovos();
  const NOME = { salRosa: 'sal rosa', enxofre: 'enxofre', bronze: 'bronze velho', vidroRaio: 'vidro de raio', ferroCeu: 'ferro que caiu do céu' };
  const vs = veiosNovos().filter(v => NOME[v.min]);
  if (vs.length && (!lug.length || R() < 0.5)) { const v = vs[R() * vs.length | 0]; return { faz: () => { for (const o of M.veios) if (o.min === v.min && Math.hypot(o.x - v.x, o.y - v.y) < 1600) descobre(G.visto, o.x, o.y, 220); }, fala: ['Um garimpeiro pagou a conta com ' + NOME[v.min] + ' e chorou quando bebeu.', 'Disse que veio ' + ({ 'a leste': 'do leste', 'a oeste': 'do oeste', 'ao sul': 'do sul', 'ao norte': 'do norte' }[rumo(v)] || rumo(v).replace('a ', 'do ')) + ' daqui. ' + longe(v), 'Risquei no seu mapa.'] }; }
  if (!lug.length) return null;
  const l = longeDe(lug, PF, 6000, 10);
  return { faz: () => descobre(G.visto, l.x, l.y, 700), fala: ['Já ouviu falar de ' + l.nome + '? Fica ' + rumo(l) + ' daqui.', longe(l) + ' Risquei no seu mapa.'] };
}
// v56: as estradas do mapa maior (o bando do pedágio, o Covil e a patrulha do Forte) moram em emboscada.js
const EMB = criaEmboscada({ deixaCorpo: b => deixaCorpo(b), pecas: () => M.terras.todas, G, eu, bandidos, gente, dist, R, entre, som, balao, abreFala, fechaFala, escolhas, extenso: n => extensoF(n), npc, corpoDeGuarda, ROUPA_FERRUGEM, sorteia, mudaFama, preso: () => joca2.preso, presoP: () => joca2, soltaDaJaula: (c, pago) => soltaJoca(c, pago), arromba: c => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur: tem(eu.corpo, 'picareta') ? 2.2 : 4.5, prox: 0.3, gesto: tem(eu.corpo, 'picareta') ? 'pica' : null }; eu.vx = eu.vy = 0; }, ergue: EST.ergue, armaDe0: b => BANDIDOS[b.n].arma,
  escuro: () => escuridao() > 0.55, poeira: () => visTorm(), menuAberto: () => !!G.menu, agoraMin: () => G.dia * 1440 + G.min, armado: () => !!(armaDe(eu) && eu.corpo.eq.arma1),
  valorDaCarga: () => [eu.corpo.grade, ...amigos().filter(a => a.carga && dist(a, eu) < 700 && a.grade).map(a => a.grade)].reduce((s, g) => s + g.l.reduce((u, i) => { const it = i.it || i; return u + (it.id && it.id !== 'cunha' && ITENS[it.id] ? precoIt(it) * (it.q || 1) : 0); }, 0), 0),
  amigosDeBriga: () => amigos().filter(a => !a.carga && dist(a, eu) < 700).reduce((n, a) => n + (a === CAO ? 0.5 : 1), 0) });
// v59: As Cinzas (o Forte, a Forja, o comboio, a Vila Queimada, o Ferro-velho e o ar pesado)
function levaAte(x, y, rente = false) {   // atravessar um muro: a tela pisca e quem anda com você vem junto (bicho de carga não passa por buraco)
  const junto = amigos().filter(a => !a.sub && a.modo !== 'espera' && a.modo !== 'fica' && !(rente && a.carga) && dist(a, eu) < 700);
  $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 120);
  Object.assign(eu, { x, y, vx: 0, vy: 0, trava: null }); cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
  junto.forEach((a, i) => Object.assign(a, { x: x - 45 - i * 40, y: y + 8, vx: 0, vy: 0 }));
}
const CIN = criaCinzas({ tempera: TEM, cama: () => FAC.e('ferrugem'), pastilha: () => BIO.tem('pastilha'), fato: (...a) => PRO.fato(...a), deixaCorpo: b => deixaCorpo(b), gazua: (c, fim) => UTI.abreQuieto(c, 2.6, fim), G, eu, bandidos, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda, tem, novoItem, sorteia, anda, move, naTela, hora, barulho, largaChao, mudaFama, prosa, abreLoja, dormir, casaEm, CASAS, cid,
  feras: FERAS, fera: (tipo, x, y, ex) => { const f = fera(tipo, x, y, ex); FERAS.push(f); return f; }, pecas: M.terras.todas, ergue: EST.ergue, armaDe0: b => BANDIDOS[b.n].arma, patrulha: () => EMB.patrulha, lutadores: () => [eu, ...amigos(), ...bandidos, ...FERAS],
  escuro: () => escuridao() > 0.55, menuAberto: () => !!G.menu || PN.aberto, agoraMin: () => G.dia * 1440 + G.min, cheio: () => pesoTotal(eu.corpo) > cargaMax(eu.corpo) * 0.75, maquina: () => raca().maquina, leva: levaAte, fogo: c => desenhaFogo(c), extenso: n => extensoF(n),
  sinal: (k, txt) => IMS.sinal(k, txt, eu, null, null), descobre: (x, y) => descobre(G.visto, x, y, 500), quebra: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.3, fim }; eu.vx = eu.vy = 0; },
  podeRefinar: it => !ITENS[it.id].ferramenta && !it.lend && (it.rar || 0) < 2,
  refina: it => { it.rar = (it.rar || 0) + 1; if (it.rar === 2 && !it.ef) { const efs = EFS_SORTE; it.ef = efs[R() * efs.length | 0]; } som.forja(); G.flash = 0.25; } });
// v60: A Arca e a Baía Seca (o portão, a praça, a fonte, o disfarce, o carro da água)
const ARC = criaArca({ G, eu, bandidos, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda, tem, novoItem, sorteia, anda, move, naTela, hora, largaChao, mudaFama, prosa, abreLoja, dormir, casaEm, CASAS, cid, dirDe,
  pecas: M.terras.todas, ergue: EST.ergue, armaDe0: b => BANDIDOS[b.n].arma, escuro: () => escuridao() > 0.55, maquina: () => raca().maquina, leva: levaAte, extenso: n => extensoF(n), passaHoras: h => passaTempo(h * 60), vibra: () => vibra(0.5, 90),
  falando: c => G.falando(c), bebe: (txt = 'Água limpa. Você tinha esquecido que água não tem cor.') => bebe(txt), olhos: () => [...gente, ...bandidos.filter(b => b.grupo === 'arca')], refresca: () => { eu.queima = 0; },
  jocaMal: () => malDeles() > 0.15, curaTudo: () => { VER.cura(); eu.sangra = 0; eu.vida = 1; eu.tala = false; eu.st = {}; DES.cura(); FER.zera(eu); dosDois(J => J.cuida()); if (raca().maquina) som.achou(); else som.enfaixa(); } });
// v61: o que cada queda deixa: quem derrubou decide, a ferida grave, a cicatriz e o diário que lembra
for (const j of NOSSOS) j.id0 = j.nosso; CAO.id0 = 'cao';
const DES = criaDestino({ solto: () => FAC.e('imperio'), G, M, IMG, eu, R, dist, entre, som, aviso, balao, abreFala, escolhas, guarda, tem, tira, bandidos, machuca, tk, treina, sabe, largaChao, soltaCarregado: () => soltaCarregado(), serGrade: g => serGrade(g), desGrade: g => desGrade(g), ondeNoMapa,
  companheiros: () => { const m = merc(); if (m) m.id0 = 'merc'; return [...soltos(), ...(m ? [m] : []), ...(CAO.dono ? [CAO] : [])]; }, joca: () => joca, joca2: () => joca2, cao: () => CAO, nome: a => a.nome,
  maquina: () => raca().maquina, escuro: () => escuridao() > 0.55, passaHoras: h => passaTempo(h * 60), camera: () => { cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2; }, recordacoes: () => recordacoes(), visto: l => !!G.visto[Math.floor(l.y / CEL) * GW + Math.floor(l.x / CEL)],
  quebra: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.3, fim }; }, quieto: (dur, fim) => { eu.estado = 'abre'; eu.acao = { c: { x: eu.x, y: eu.y + 30 }, t: 0, dur, prox: 0.4, fim, quieto: true }; },
  abreBau: grade => abrePainel(ctxPainel, 'inventario', { nome: 'Baú dos guardas', grade, bau: true }) });
// v62: O Verde (o mato que esconde, a chuva, a febre, os da Folha, a Dona Serra, a Cidade engolida por dentro e a pesca)
const VER = criaVerde({ guiaDoMato: () => VID.jurema(), untado: () => BIO.tem('pastaFolha'), deixaCorpo: b => deixaCorpo(b), G, eu, bandidos, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda, novoItem, sorteia, naTela, hora, largaChao, prosa, abreLoja, dormir, casaEm, CASAS, ITENS, cid, barulho, abrigado, agoraMin, apagaRastros,
  feras: FERAS, fera: (tipo, x, y, ex) => { const f = fera(tipo, x, y, ex); FERAS.push(f); gente.push(f); return f; }, pecas: M.terras.todas, coisas: () => M.coisas, ergue: EST.ergue, armaDe0: b => BANDIDOS[b.n].arma, escuro: () => escuridao() > 0.55, maquina: () => raca().maquina,
  passaHoras: h => passaTempo(h * 60), vibra: () => vibra(0.5, 120), bebe: txt => bebe(txt), refresca: () => { eu.queima = 0; }, lembra: txt => DES.lembra(txt), sinal: (k, txt) => IMS.sinal(k, txt, eu, null, null),
  derruba: () => derruba(eu, { folha0: true }), quebra: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.3, fim, quieto: true }; eu.vx = eu.vy = 0; },
  jocaMal: () => malDeles() > 0.15, curaTudo: () => { eu.sangra = 0; eu.vida = 1; eu.tala = false; eu.st = {}; DES.cura(); VER.cura(); FER.zera(eu); dosDois(J => J.cuida()); if (raca().maquina) som.achou(); else som.enfaixa(); } });
// v63: a base, um lugar seu no deserto (tudo mora em base.js)
const VPE = criaVilaPedra({ doCovil: () => FAC.e('bandidos'), G, eu, dist, R, entre, cid, cidadao, bandidos, abreFala, escolhas, som, balao, aviso, naTela, anda, move, hora, prosa, mudaFama, sorteia, barulho, procura: (...a) => COM.procura(...a), ergue: EST.ergue, armaDe0: b => BANDIDOS[b.n].arma, guarda: b => (deixaCorpo(b), Object.assign(b, { caido: true, oculto: true, revistado: true, irritado: false, morreuT: null, ia: 'caido', alvoLuta: null, chamado: false })),
  abreLoja: q => abreLoja(q), dormir: s => dormir(s), passaHoras: h => passaTempo(h * 60), maquina: () => raca().maquina, cura: v => { eu.sangra = 0; eu.vida = 1; FER.alivia ? FER.alivia(eu, v) : 0; }, extenso: n => extensoF(n), nomeIt, da: id => { if (guarda(eu.corpo.grade, id, 1)) largaChao(id, 1); }, boato: () => boato(), lembra: t => DES.lembra(t), fato: (...a) => PRO.fato(...a), pedra: (x, y) => CAN.solta(x, y), esvazia: () => esvaziaVila(),
  temGazua: () => conta(eu.corpo.grade, 'gazuas') > 0, gazua: (c, fim) => UTI.abreQuieto(c, 2.6, fim), falaMerc: c => falaMerc(c), dispensa: (c, q) => dispensa(c, q), bode: () => cargaDe('bode'), precoBode: () => CARGA.bode.preco, sobreBode: () => CARGA.bode.desc, compraBode: () => compraCarga('bode'), cobre: () => COB });
gente.push(...VPE.l.filter(c => !gente.includes(c)), ...VPE.cobra); cidadaos.push(...VPE.l.filter(c => !cidadaos.includes(c)), ...VPE.cobra);
const COB = criaCobre({ G, eu, dist, R, entre, som, aviso, balao, abreFala, escolhas, conta, tira, guarda, tem, coisas: M.coisas, bandidos, casaEm, cidadao, hora, anda, move, treina, empurra: p => empurra(p, M.coisas, []), escuridaoFora, corDoCeu: () => corDoCeu(hora()), escuro: () => ehNoite(),
  vai: (id, [x, y]) => { for (const o of amigos()) if (o.sub && dist(o, eu) < 900) o.sub = false; entraCasa(id); eu.x = x; eu.y = y; cam.x = x - VW / 2; cam.y = y - VH / 2; }, sai: (id, p) => { saiCasa(id); eu.x = p.x; eu.y = p.y + 20; cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2; },
  passaHoras: h => passaTempo(h * 60), vibra: (f, t) => vibra(f, t), machuca: (p, k) => machuca(p, k), apaga: () => derruba(eu, { fera: true }), lembra: t => DES.lembra(t), sinal: (k, txt) => IMS.sinal(k, txt, eu, null, null), quebra: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.3, fim, quieto: true }; eu.vx = eu.vy = 0; }, largaChao: (id, n) => largaChao(id, n), solta: (x, y) => CAN.solta(x, y),
  comCida: () => { const c = cidadao('cida'); return c.contratado && !c.caido && dist(c, eu) < 900 ? c : null; }, cheio: () => Math.min(1, pesoTotal(eu.corpo) / cargaMax(eu.corpo)), pesado: () => pesoTotal(eu.corpo) > cargaMax(eu.corpo) * 0.85, conf: v => VPE.conf(v), confia: () => G.vp.conf + (G.vp.vit ? 0.3 : 0), falaTonico: c => falaCidadao(c), mae: () => FERAS.some(f => f.fera === 'mae' && !f.caido && !f.morto) });
// 26/12/2026: as cinco regiões vivas (vidas.js e um arquivo para cada uma)
const VID = criaVidas({ caravana: (loja, volta) => COMC.opcoes(LUGAR_DA_LOJA[loja], volta), G, eu, dist, R, entre, cid, cidadao, cidadaos, bandidos, gente, abreFala, escolhas, som, balao, aviso, naTela, anda, move, hora, prosa, mudaFama, sorteia, barulho, conta, tira, guarda, tem, novoItem, treina, largaChao, faisca, ICONE, coisas: [...new Set([...M.coisas, ...M.terras.todas])],
  CARGA, CARGAS, FERA, feras: FERAS, get BIO() { return BIO; }, CIN, procura: (...a) => COM.procura(...a), ergue: EST.ergue, armaDe0: b => BANDIDOS[b.n].arma, guardaB: b => (deixaCorpo(b), Object.assign(b, { caido: true, oculto: true, revistado: true, irritado: false, morreuT: null, ia: 'caido', alvoLuta: null, chamado: false })),
  inimigos: () => [...bandidos, ...ferasBravas()], derruba: (o, at) => derruba(o, at), casaEm, amigos: () => amigos(), empurra: p => empurra(p, M.coisas, []), extenso: n => extensoF(n), boato: () => boato(), lembra: t => DES.lembra(t), sinal: (k, txt) => IMS.sinal(k, txt, eu, null, null), falaMerc: c => falaMerc(c), carga: cargaDe, compraCarga: t => compraCarga(t), bebe: t => bebe(t),
  abreLoja: q => abreLoja(q), dormir: s => dormir(s), passaHoras: h => passaTempo(h * 60), maquina: () => raca().maquina, maquinaDe: o => ehMaquina(o), cura: v => { eu.sangra = 0; eu.vida = 1; FER.alivia(eu, v); }, machuca: (p, k) => machuca(p, k), apaga: () => derruba(eu, { fera: true }), vibra: (f, t) => vibra(f, t), treme: v => { G.tremor = Math.max(G.tremor, v); }, clarao: v => { G.flash = Math.max(G.flash, v); },
  larga: (id, n, x, y) => largaChao(id, n, null, x, y), quebra: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.3, fim, quieto: true }; eu.vx = eu.vy = 0; }, entraCasa: id => entraCasa(id), saiCasa: id => saiCasa(id), sai: (id, p) => { saiCasa(id); if (p) { eu.x = p.x; eu.y = p.y; cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2; } },
  leva: (x, y, h) => { $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 900); const l = [...amigos(), CAO, ...CARGAS].filter(o => o && !o.caido && !o.sub && (o !== CAO || CAO.dono) && (!o.carga || o.dono && o.modo === 'segue') && o.modo !== 'espera' && dist(o, eu) < 700); Object.assign(eu, { x, y, vx: 0, vy: 0 }); l.forEach((o, i) => { Object.assign(o, { x: x - 50 - i * 34, y: y + 30 + (i % 2) * 34, vx: 0, vy: 0, rota: null }); empurra(o, M.coisas, []); }); cam.x = x - VW / 2; cam.y = y - VH / 2; passaTempo(h * 60); mundoAnda(); },
  duasCheias: d => duasCheias(d), regiao: () => { const r = regiaoEm(eu.x, eu.y, 0.95); return r && r.id; }, aguaPerto: () => aguaPerto(eu), cidade: LUGAR.cidade, apagaRastros, pier: peloPier, senta: on => { eu.agachado = on; } });
gente.push(...VID.gente.filter(c => !gente.includes(c))); cidadaos.push(...VID.gente.filter(c => !cidadaos.includes(c)));
const BAS = criaBase({ tempera: TEM, soltos: () => FOG.soltos(), noCorpo: r => MEMB.receitas().some(q => q.nome === r.nome), G, M, eu, dist, entre, som, aviso, escolhas, serGrade: g => serGrade(g), desGrade: g => desGrade(g), CARGAS, TELA, bandidos, gente, companhia: () => equipe(), noSal: (x, y) => noBranco(x, y), patio: p => COMC.patio(p), parede: p => SOLO.parede(p), bravas: () => ferasBravas(), cam: () => cam, vista: () => ({ x: cam.x, y: cam.y, w: VW, h: VH }), semMao: () => G.semMao, temCru: () => temCru(), COZIDO, R, CASAS, entraCasa: id => entraCasa(id), cid, cidadaos, anda, move, naTela, balao, abreFala, hora, bebe: txt => bebe(txt), escuro: () => escuridao() > 0.55, bancada: () => bancada('casa'), mudouRoupa: () => vesteEu(), corpoDeGuarda, lugarAberto,
  ladroes: () => EST.ladroes, ergue: EST.ergue, sai: DON.sai, feras: FERAS, visitaDaLua: () => DIN.visita(), sorteia, mudaFama: (q, d) => mudaFama(q, d), fala: () => !!G.fala || !!G.menu || PN.aberto,
  larga: (id, n) => largaChao(id, n), largaIt: (it, x, y) => largaChao(it.id, it.q, it, x + entre(-40, 40), y + entre(0, 40)), vibra: () => vibra(0.3, 80), descobre: (x, y) => descobre(G.visto, x, y, 700), lembra: txt => DES.lembra(txt), maquina: () => raca().maquina, chuva: () => VER.chove(), gaiola: p => CAT.menuGaiola(p), noCativeiro: p => CAT.dentro(p), nomeCativo: f => CAT.quem(f), naMao: () => CAT.naMao(), levaram: id => CAT.levaram(id),
  quebra: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 1e9, bate: 0.3, fim }; eu.vx = eu.vy = 0; }, passaHoras: h => passaTempo(h * 60), treina: h => treina('forca', 0.12 * h), aprende: (k, q) => treina(k, q), sabe, tk, empurra: () => empurra(eu, M.coisas, []),
  dormir: msg => { if (eu.need.sono < 0.3) aviso('Você não está com sono.', 2); else comecaEvento('sono', { seguro: true, casa: !!msg, msg }); }, abreBau: (nome, grade) => abrePainel(ctxPainel, 'inventario', { nome, grade, bau: true }) });
// v64: o Mar de Dunas (o vento que muda o lugar, o povo que não para, o que vive embaixo)
const DUN = criaDunas({ MH, pisaMacio: () => UTI.patas() || VID.cargaPerto('leve', 420), G, eu, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda, guardaIt, largaChao, prosa, abreLoja, dormir, casaEm, CASAS, ITENS, cid, chapeu, serIt, desIt, apagaRastros, pecas: M.terras.todas, fogos: M.fogos, entraCasa: id => entraCasa(id),
  fera: (tipo, x, y, ex) => { const f = fera(tipo, x, y, ex); FERAS.push(f); gente.push(f); return f; }, pecaDe: n => ({ get img() { return IMG[n]; } }), nitida: img => NIT.da(img), escuro: () => escuridao() > 0.55, vibra: (f, t) => vibra(f, t), bebe: txt => bebe(txt), lembra: txt => DES.lembra(txt), sinal: (k, txt) => IMS.sinal(k, txt, eu, null, null),
  descobre: (x, y) => descobre(G.visto, x, y, 520), barra: (x, y) => M.terras.barra(x, y), brigando: () => [...bandidos, ...FERAS].some(b => b.ia === 'luta' && !b.caido && !b.oculto && dist(b, eu) < 700), outros: () => [...bandidos, ...FERAS, ...amigos()], derrubaOutro: o => derruba(o, { duna: true }), engole: () => derruba(eu, { duna: true }),
  quebra: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.3, fim, quieto: true }; eu.vx = eu.vy = 0; } });
// v65: o norte do Sal Branco (o farol que ainda acende e a mina que as Correntes largaram)
const NOR = criaSalNorte({ G, eu, gente, cidadaos, coisas: M.coisas, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda, tem, casaEm, cid, chapeu, anda, move, naTela, lugarAberto, sorteia, dormir, hora, noite: () => escuridaoFora() > 0.55, dia: () => 1 - escuridaoFora(),
  fera: (tipo, x, y, ex) => { const f = fera(tipo, x, y, ex); FERAS.push(f); gente.push(f); return f; }, largaChao: (id, n, it = null, x = eu.x, y = eu.y + 20) => largaChao(id, n, it, x, y),
  vai: (id, [x, y]) => { for (const o of amigos()) if (o.sub && dist(o, eu) < 900) o.sub = false; entraCasa(id); eu.x = x; eu.y = y; cam.x = x - VW / 2; cam.y = y - VH / 2; },   // quem anda com você desce junto (segueNoTunel)
  sai: (id, p) => { saiCasa(id); if (p) { eu.x = p.x; eu.y = p.y + 30; cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2; } }, solta: () => { if (eu.estado === 'minera') { eu.estado = 'livre'; eu.acao = null; } },
  quebra: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.3, fim, quieto: true }; eu.vx = eu.vy = 0; }, cava: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.4, fim }; eu.vx = eu.vy = 0; },
  vibra: (f, t) => vibra(f, t), machuca: (p, k) => machuca(p, k), apaga: () => derruba(eu, { fera: true }), lembra: txt => DES.lembra(txt), prosa: (...a) => prosa(...a), sinal: (k, txt) => IMS.sinal(k, txt, eu, null, null), fama: (q, d) => mudaFama(q, d),
  descobre: (x, y, r) => descobre(G.visto, x, y, r), zoom: z => { const a = TELA.zoom; TELA.zoom = z; ajusta(); return a; }, camera: (x, y) => { cam.x = x - VW / 2; cam.y = y - 40 - VH / 2; },
  ladroes: () => EST.ladroes, ergue: (...a) => EST.ergue(...a), saiDaqui: b => DON.sai(b), ocupado: () => !!DIN.visita() || !!BAS.visita() || EST.ladroes.some(b => !b.oculto && !b.caido) });
// v66: os itens novos (o que voa, o que cava, o que sobe muro: tudo mora em utensilios.js)
const UTI = criaUtensilios({ noRumo: () => alvoNoRumo(), olhou: (x, y) => VAZ.olhou(x, y, 520), papelBranco: (x, y) => VAZ.papelBranco(x, y), fato: (...a) => PRO.fato(...a), sabe, aula: o => HAB.aula(o), comecaArco, soltaFlecha, G, eu, R, dist, entre, som, aviso, balao, escolhas, abreFala, serGrade: g => serGrade(g), desGrade: g => desGrade(g), bandidos, feras: FERAS, FERA, cao: CAO, vesteProcurado: vestePronto, chaoEm: (x, y, sub) => IMS.chaoEm(x, y, sub), maquina: () => raca().maquina, angDe, dirDe, tk, treina, recebe, barulho, naTela, ehMaquina,
  balaoDe: (o, txt) => { if (!o.fera && naTela(o)) balao(o, txt, 1.8, 0.1); }, largaChao, faisca, poeira: (x, y, n) => { for (let i = 0; i < n; i++) G.poeira.push({ x: x + entre(-14, 14), y: y - 2, vx: entre(-60, 60), vy: entre(-70, -10), t: 0, v: entre(0.35, 0.7), tam: 2 + (R() * 2 | 0), c: AREIA[3] }); },
  querCorrer: () => A.corre(), abreGrade: (nome, grade, aoFechar) => abrePainel(ctxPainel, 'inventario', { nome, grade, bau: true, aoFechar }), mudouRoupa: () => vesteEu(), fechaPainel: () => { if (PN.aberto) fechaPainel(); }, escuro: () => escuridao() > 0.55, descobre: (x, y, r) => descobre(G.visto, x, y, r),
  quieto: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.3, fim, quieto: true }; eu.vx = eu.vy = 0; }, barra: (x, y) => M.terras.barra(x, y), coisas: M.coisas, confiaFolha: v => VER.confia(v), confiaFendas: v => confia(v), leva: levaAte, anda, move, gesto,
  curaGrave: p => { DES.cura(p); eu.ferida[p] = Math.min(eu.ferida[p], 0.3); }, pingo: () => G.sangue.push({ x: eu.x + entre(-10, 10), y: eu.y + entre(-3, 3), t: 0, tam: 2, oleo: !!raca().maquina }), passaHoras: h => passaTempo(h * 60), guardaPerto: () => CAR.recebe(),
  soltaJoca: c => soltaJoca(c), jaulaDeles: c => EMB.jaula(c), sombra, pixArte: (...a) => pixArte(...a), IMG, pecas: cen.pecas, folha: folhaNova, poePeca, rotulo, agrediu: o => { if (protegido(o)) EST.agrediu(o); } });
// de máscara ninguém sabe quem você é: a fama não ajuda nem atrapalha
G.fama = k => (semRosto(eu.corpo) ? 0 : FAC.fama(k, G.rep[k]));
// 29/12/2026: a sua caravana, as bancas e o que as cidades viram quando você abastece: comercio.js
const COMC = criaComercio({ G, eu, M, dist, som, aviso, balao, abreFala, escolhas, R, entre, serGrade: g => serGrade(g), desGrade: g => desGrade(g), CARGA, cidadaos, gente, cid, corpoDeGuarda, sorteia, anda, move, naTela: o => naTela(o) && !!o.sub === !!eu.sub, hora, agoraMin, agoraDia, extenso: n => extensoF(n), IMG,
  fera: (tipo, x, y, ex) => fera(tipo, x, y, ex), visto: (x, y) => vistoEm(x, y), conhecido: l => conhecido(l), temMapa: id => !!(G.cart && G.cart.r[id]), patioDaBase: () => BAS.doTipo('patio')[0] || null, bausDaBase: () => BAS.baus(), desenhoDaBase: n => BAS.desenho(n), carregaDaBase: n => BAS.carrega(n),
  abreBau: (nome, grade) => abrePainel(ctxPainel, 'inventario', { nome, grade, bau: true }), largaIt: (it, x, y) => largaChao(it.id, it.q, it, x + entre(-40, 40), y + entre(0, 40)), ladroes: () => EST.ladroes, ergue: (...a) => EST.ergue(...a), sai: b => DON.sai(b), ocupado: () => !!DIN.visita() || !!BAS.visita(), fato: (...a) => PRO.fato(...a), lembra: t => DES.lembra(t),
  nomeBicho: t => FERA[t].nome, bichoDe: lug => ({ vilapedra: 'bode', beirafunda: 'capivarao', queimada: 'mulaferro', porto: 'cascolargo', mosteiro: 'lanudo' })[lug], escuro: () => escuridao() > 0.45, risco: () => (FAC.e('guilda') ? 1.25 : FAC.e('bandidos') ? 0.6 : 1), escolta: () => FAC.preco('guilda', 30), vendeu: n => treina('comercio', n * 0.002), pecaNova: (nome, x, y) => { const p = cen.pecas[nome]; return p ? { tipo: 'peca', nome, x, y, img: IMG[nome], ox: p.pe[0], oy: p.pe[1], raio: p.raio || 0 } : null; },
  rumo: rumoLonge });
function rumoLonge(p) { const dx = p.x - eu.x, dy = p.y - eu.y, k = Math.hypot(dx, dy), l = ['a leste', 'a sudeste', 'ao sul', 'a sudoeste', 'a oeste', 'a noroeste', 'ao norte', 'a nordeste'][(Math.round(Math.atan2(dy, dx) / 0.7854) + 8) % 8]; return (k < 6000 ? 'perto, ' : k < 30000 ? 'umas horas ' : 'longe, ') + l; }
// 29/12/2026: pertencer a uma facção (posto, emblema, serviço, traição, tomar um lugar): faccoes.js
const livrePerto = (x, y) => { const p = { x, y, raio: 18, vx: 0, vy: 0, sub: false }; empurra(p, M.coisas, []); return { x: Math.round(p.x), y: Math.round(p.y) }; };
const FAC = criaFaccoes({ G, eu, R, dist, som, aviso, balao, abreFala, escolhas, bandidos, gente, cidadaos, npc, cid, corpoDeGuarda, DON, ergue: EST.ergue, sai: DON.sai, podeVir: () => DON.podeVir(), sorteia, armaDe0: b => BANDIDOS[b.n].arma, anda: (...a) => anda(...a), guia: (...a) => COM.guia(...a), lugarAberto, perto: livrePerto, mudaFama, confia,
  fora: () => { const a = R() * 6.283; return { x: eu.x + Math.cos(a) * (VW / 2 + 160), y: eu.y + Math.sin(a) * (VH / 2 + 220) }; }, naTela: o => naTela(o) && !!o.sub === !!eu.sub, conhecido: l => conhecido(l), mascara: () => semRosto(eu.corpo), lembra: t => DES.lembra(t), fato: (...a) => PRO.fato(...a), extenso: n => extensoF(n), meus: o => amigos().includes(o) || !!o && !!o.fac,
  tira: (g, id, q) => tira(g, id, q), da: (id, q = 1) => { const s = guarda(eu.corpo.grade, id, q); if (s) largaChao(id, s); }, contrabando: () => contrabando(), pedagios: () => G.emb.t.filter(t => t.dono === 'bando' && t.livre <= G.dia).length, descobre: (x, y, r) => descobre(G.visto, x, y, r), rumo: rumoLonge,
  aguaBoa: () => AGUADAS.filter((a, i) => G.vaz.on[i]).sort((a, b) => dist(a, eu) - dist(b, eu))[0], paraBomba: () => { M.bomba.parada = true; G.fendas.canta = G.dia; PRO.fato('bomba'); }, onde: { acampamento: LUGAR.acampamento, encruzilhada: ENCRUZILHADA, tuneis: TUNEL.boca, raspagem: LUGAR.raspagem },
  some: h => { $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 900); passaTempo(h * 60); mundoAnda(); Object.assign(eu.need, { fome: 0.2, sede: 0.1, sono: 0 }); eu.vida = Math.max(eu.vida, 0.8); },
  de: p => (p === armeiro || guardas.includes(p) || patrulhaF.includes(p) || p.nome === 'Guarda da Ferrugem' || CIN.tira(p) ? 'ferrugem' : ARC.tira(p) || p.id === 'cobrador' ? 'imperio' : p.id === 'odete' || p.caravana !== undefined || p.grupo === 'escolta' ? 'guilda' : p.inimigo ? (['pedagio', 'covil'].includes(p.grupo) || !p.grupo ? 'bandidos' : null) : p.fendas ? 'fendas' : cidadaos.includes(p) ? 'moradores' : null) });
// 31/12/2026: a escolta da Guilda (escolta.js), o medo que o bandido comum tem de quem ficou forte (respeito.js), o que há no corpo de quem caiu (bolsos.js) e as marcas no mapa (marcas.js)
const nossoOuEu = o => o === eu || !!o && amigos().includes(o);
const ESC = criaEscolta({ negada: l => { const r = regiaoEm(l.x, l.y, 1.1); return !!r && r.id === 'dunas'; }, G, eu, R, dist, som, aviso, balao, abreFala, escolhas, npc, gente, corpoDeGuarda, conhecido: l => conhecido(l), preco: n => FAC.preco('guilda', n), extenso: n => extensoF(n), rumo: rumoLonge, perto: livrePerto, naTela: o => naTela(o) && !!o.sub === !!eu.sub, anda: (...a) => anda(...a), guia: (...a) => COM.guia(...a), preso: () => DES.preso(), lembra: t => DES.lembra(t),
  fora: () => { const a = R() * 6.283; return { x: eu.x + Math.cos(a) * (VW / 2 + 160), y: eu.y + Math.sin(a) * (VH / 2 + 220) }; }, daPaz: o => !!o.inimigo && !o.fera && amistoso(o), contrabando: () => [eu.corpo.grade, ...soltos().map(j => j.corpo.grade), ...CARGAS.filter(f => f.dono && f.modo === 'segue').map(f => f.grade)].some(g => g.l.some(e => ITENS[e.it.id].ilegal)) });
const RESP = criaRespeito({ G, eu, R, dist, bandidos, balao, angDe, dirDe, mascara: () => semRosto(eu.corpo), arma: () => armaDe(eu), defesa: k => defesa(eu.corpo, k), doPortao: b => doPortao(b), amistoso: b => amistoso(b), nosso: nossoOuEu, naTela: o => naTela(o), anda: (...a) => anda(...a), move: (...a) => move(...a) });
const BOL = criaBolsos({ G, eu, R, entre, som, aviso, bandidos, dist, largaChao: (...a) => largaChao(...a), armaNoCorpo: it => armaNoCorpo(it), fechaPainel: () => fechaPainel(), painel: L => { abrePainel(ctxPainel, 'inventario', L); },
  segura: mouse => E.teclas.has('KeyE') || E.pad.segura.has(3) || mouse && E.mouse.esquerdo, arqueiro: b => ITENS[BANDIDOS[b.n].arma]?.classe === 'arco',
  prova: b => { if (!b.cacado || qd(b.cacado) >= 2) return false; G.q.quadro[b.cacado] = 2; return true; },
  lendaria: b => { const k = b.boss === 'brasa' ? 'brasaViva' : LEND_DE[b.cacado] || (b.boss === 'capataz' ? 'elo' : null); if (!k || G.lendas[k]) return null; G.lendas[k] = 1; return novaLendaria(k); } });
const MRC = criaMarcas({ G });
// 31/12/2026: quem você criou (pessoal.js): de onde veio, o nome, a voz e o barbeiro. A tela é criacao.js
const PES = criaPessoal({ G, eu, dist, balao, abreFala, escolhas, som, soltos: () => soltos(), calmo: () => !G.fala && !G.menu && !PN.aberto && !G.evento && G.modo === 'jogo' && !bandidos.some(b => b.alvoLuta && dist(b, eu) < 700), tela: (jeito, f) => telaDoBarbeiro(jeito, f) });
// v68: gente viva (conversa na estrada e na fogueira, o que os companheiros acham de você, a rua que fala): prosa.js
// v68: o segredo do mundo em pedaços (falas, papéis, marcas no cenário, o rádio do ônibus e "o que me contaram"): segredo.js
const SEG = criaSegredo({ G, eu, R, som, abreFala, aviso, aprende: id => aprende(id), lembra: (t, k) => DES.lembra(t, k), hora: () => G.min / 60, onibus: LUGAR.onibus, diz: l => PRO.diz(l), regiao: (x, y) => (r => r && r.id)(regiaoEm(x, y, 0.95)) || null, branco: (x, y) => noBranco(x, y) });
const PRO = criaProsa({ forte: () => RESP.conhecido(), ouve: t => SEG.ouve([t]), G, eu, R, dist, nossos: NOSSOS, balao, abreFala, escolhas, aviso, som, angDe, dirDe, LUGAR, naTela: o => naTela(o) && !!o.sub === !!eu.sub, gente: () => gente, passaTempo, lembraDia: (t, k) => DES.lembra(t, k), sara: j => FER.zera(j),
  noite: () => ehNoite(), regiao: (x, y) => (r => r && r.id)(regiaoEm(x, y, 0.95)) || null, branco: () => !eu.sub && noBranco(eu.x, eu.y), fendas: () => !eu.sub && naFenda(eu.x, eu.y), chove: () => VER.chove() > 0.2, visto: k => !!G.visto[Math.floor(LUGAR[k].y / CEL) * GW + Math.floor(LUGAR[k].x / CEL)],
  tem: id => conta(eu.corpo.grade, id) > 0, pesado: j => COM.peso(j) > COM.max(j), painel: () => PN.aberto, mascara: () => semRosto(eu.corpo), daPaz: p => IMS.daPaz(p), devolve: it => { if (guardaIt(eu.corpo.grade, it) > 0) largaChao(it.id, it.q || 1, it); },
  briga: () => [...bandidos, ...ferasBravas()].some(o => !o.caido && !o.oculto && o.ia === 'luta' && !!o.sub === !!eu.sub && dist(o, eu) < 850), temCru: () => temCru(), fogos: () => M.fogos,
  perigo: () => bandidos.some(b => !b.caido && !b.oculto && !b.apagado && !!b.sub === !!eu.sub && dist(b, eu) < (b.ia === 'luta' ? 900 : 560) && !amistoso(b) && !protegido(b) && !doPortao(b)) || ferasBravas().some(f => !f.caido && !f.oculto && f.ia === 'luta' && dist(f, eu) < 900),
  devendo: () => !!(G.din && G.din.divida && G.dia > G.din.divida.ate), presosPerto: () => cidadao('sesh').preso && dist(cidadao('sesh'), eu) < 520, aindaPresos: () => !!cidadao('sesh').preso,
  casaDeles: { joca: [36660, 8600], joca2: [LUGAR.guilda.x + 190, LUGAR.guilda.y + 170] } });
// rivais com nome: quem te derruba pode virar alguém, e voltar (rivais.js)
const RIV = criaRivais({ G, eu, bandidos, marcado: DON.marcado, comparsas: DON.comparsas, poupado: DON.poupado, dist, R, entre, som, balao, abreFala, escolhas, aviso, naTela: o => naTela(o) && !!o.sub === !!eu.sub, noite: () => escuridao() > 0.5, mascara: () => semRosto(eu.corpo), classe: b => armaDe(b).classe,
  serveArma: id => ITENS[id] && ITENS[id].tipo === 'arma' && !ITENS[id].soEu && !ITENS[id].ferramenta && !ITENS[id].tiro && !ITENS[id].maos && BANDIDOS.some(b => b.arma === id), armaDe0: b => BANDIDOS[b.n].arma, serIt, desIt, novoItem, nomeIt, sorteia, largaChao, guardaIt, guarda: (id, q) => { if (guarda(eu.corpo.grade, id, q)) largaChao(id, q); }, conta: id => conta(eu.corpo.grade, id), tira: (id, q) => tira(eu.corpo.grade, id, q),
  ergue: EST.ergue, sai: DON.sai, podeVir: () => DON.podeVir(), lugarAberto, barra: (x, y) => M.terras.barra(x, y), vista: () => [VW, VH], companheiros: () => amigos(), fato: (...a) => PRO.fato(...a), lembra: t => DES.lembra(t), mudaFama, anda: (...a) => anda(...a), move: (...a) => move(...a), angDe, dirDe, derruba,
  prende: (b, no) => CAT.prende(b, no, true), mata: b => CAT.mata(b), boatoDonos: () => DON.boato(), temCofre: () => !!cofrePerto(), mostraCofre: () => { const a = cofrePerto(); if (!a) return false; a.marcado = true; descobre(G.visto, a.x, a.y, 220); som.pagina?.(); return true; } });
// v72: quem cai apaga em vez de morrer; prender, puxar na corrente, a gaiola da base e o que vem depois: cativos.js
const CAT = criaCativos({ bolsos: () => BOL, vendeuGente: () => FAC.vendeuGente(), G, eu, R, dist, entre, som, aviso, balao, abreFala, escolhas, bandidos, gente, npc, CAR, RIV: () => RIV, naTela: o => naTela(o) && !!o.sub === !!eu.sub, mascara: () => semRosto(eu.corpo), povo: () => [zuleica, celeste, armeiro, ...guardas, ...patrulhaF, ...EMB.patrulha, ...DON.guardas, ...cidadaos],
  sumiu: (b, corpo) => { if (b.procurado) { G.presos++; G.proxProcurado = G.dia + 2; if (corpo) setTimeout(() => aviso('O cartaz pedia vivo. Assim, ninguém paga.', 3), 2700); } if (!corpo) Object.assign(b, { caido: true, oculto: true, revistado: true, carregado: false, acordaEm: 0, morreuT: null, ia: 'caido' }); },
  some: b => some(b), corpo: p => deixaCarcaca(p), agoraDia, largaChao, gesto: (c, dur, fim) => { if (eu.estado !== 'livre' || eu.caido) return; eu.ang = angDe(c.x - eu.x, c.y - eu.y); eu.dir = dirDe(eu.ang); eu.trava = null; eu.estado = 'abre'; eu.acao = { c: { x: c.x, y: c.y }, t: 0, dur, prox: 0.3, fim, quieto: true }; eu.vx = eu.vy = 0; },
  poeira: (x, y, n) => { for (let i = 0; i < n; i++) G.poeira.push({ x: x + entre(-26, 26), y: y + entre(-4, 6), vx: entre(-40, 40), vy: entre(-26, -6), t: 0, v: entre(0.4, 0.8), tam: 1 + (R() * 3 | 0), c: AREIA[3] }); }, vibra: () => vibra(0.4, 110), fato: (...a) => PRO.fato(...a), escamado: () => eu.raca === 'escamado', amistoso, mudaFama, confia,
  lembra: t => DES.lembra(t), entregaProcurado, lugarAberto, descobre: (x, y, r) => descobre(G.visto, x, y, r), temCofre: () => !!cofrePerto(), mostraCofre: () => { const a = cofrePerto(); if (a) { a.marcado = true; descobre(G.visto, a.x, a.y, 220); } return !!a; }, boatoBom, treina, olhos: () => [...gente, ...FERAS], escuro: () => escuridao() > 0.55, hora,
  briga: () => [...bandidos, ...ferasBravas()].some(o => !o.caido && !o.oculto && o.ia === 'luta' && !!o.sub === !!eu.sub && dist(o, eu) < 850), guardas: () => todosGuardas().filter(o => !o.inimigo), ritmo: () => ritmo(G.min), anda, move, angDe, dirDe, companheiros: () => amigos().filter(a => !a.carga && dist(a, eu) < 900).length, vesteProcurado: vestePronto,
  pegadas: (de, ate) => { trilhaAte(de, ate, agoraDia()); }, base: () => BAS.cativos });
const cofrePerto = () => (G.achados || []).filter(a => a.tipo === 'cofre' && !a.marcado).sort((a, b) => dist(a, eu) - dist(b, eu))[0];
const doPortao = b => CIN.tira(b) || ARC.tira(b) || VER.tira(b);   // guarda de cidade fechada: não é bandido
// v58: o que faz sentir o lugar (chão que soa diferente, gente que entra pela porta e repara em você, vento, véspera da tempestade...)
const IMS = criaImersao({ forte: () => RESP.conhecido(), G, M, IMG, eu, R, entre, dist, som, balao, naTela, casaEm, anda, move, angDe, dirDe, noSal, naFenda, noBranco, CASAS, LUGAR, abafa, vibra, aviso, escuridao,
  aguas: [[LUGAR.oasis, 900], [LAGO, (LAGO.rx || 0) + 500], ...PARADAS.map(([x, y]) => [{ x, y }, 480]), [LUGAR.poco, 260], [FONTE, 520]],
  calou: p => { if (G.fala && G.fala.quem === p.nome) fechaFala(); }, falando: p => G.falando(p),
  brigando: () => [...bandidos, ...FERAS].filter(b => b.ia === 'luta' && !b.caido && !b.oculto && dist(b, eu) < 900), gente: () => gente, maquina: () => raca().maquina,
  temBicho: () => amigos().some(a => a.fera && dist(a, eu) < 300), vista: () => ({ x: cam.x, y: cam.y, w: VW, h: VH }), cao: () => CAO, aberto: id => !cidadao(id).oculto, marcado: () => !(eu.corpo.eq.cabeca && ['veuB', 'elmoD', 'capaceteF'].includes(eu.corpo.eq.cabeca.id)) && G.dest.marcas.some(m => m.l === 'rosto') });
// v74: o grande deserto do meio mora em vazio.js
// 26/12/2026: o que cada bioma vende de seu, os preparos, o cofre, os cartazes e as casas de alugar longe do começo (biomas.js)
const BIO = criaBiomas({ G, eu, som, aviso, abreFala, escolhas: (...a) => escolhas(...a), agoraMin: () => G.dia * 1440 + G.min, maquina: () => raca().maquina, serGrade: g => serGrade(g), desGrade: x => desGrade(x),
  dias: n => diasEmPalavra(n), abreLoja: q => abreLoja(q), cofre: (quem, volta) => DIN.menuCofre(volta, quem), volta: (quem, op) => escolhas(quem, op), entra: id => entraCasa(id), quadro: () => falaQuadro(true), dormir: () => dormir(true, true),
  abreGrade: (nome, grade) => abrePainel(ctxPainel, 'inventario', { nome, grade, bau: true }) });
const VAZ = criaVazio({ G, eu, M, R, dist, entre, som, aviso, balao, escolhas, IMG, cen, pecas: M.terras.todas, cargas: CARGAS, cao: CAO, naTela, hora, gesto, treina, comecaEvento, maquina: () => raca().maquina, mundoAnda: () => mundoAnda(), passaHoras: h => passaTempo(h * 60), escuro: () => escuridao() > 0.4,
  amigos: () => amigos(), nossos: () => soltos().filter(j => !j.sub), sinal: (...a) => IMS.sinal(...a), faz: (...a) => UTI.faz(...a), pisaMacio: () => UTI.patas(), empurra: p => empurra(p, M.coisas, []), barra: (x, y) => M.terras.barra(x, y), sabeOnde: () => { if (!G.cart.b.vazio) G.cart.b.vazio = G.dia; },
  briga: () => [...bandidos, ...ferasBravas()].some(o => !o.caido && !o.oculto && o.ia === 'luta' && !!o.sub === !!eu.sub && dist(o, eu) < 800), cela: () => DES.ondePrende({ grupo: 'correntes' }), prende: () => DES.prende(DES.ondePrende({ grupo: 'correntes' })), lembra: t => DES.lembra(t), comEscamado: () => eu.raca === 'escamado' || !joca.preso && dist(joca, eu) < 1200 });
// v73: os bichos do mapa novo (depois de todos os outros, por causa dos saves)
gruposDeLonge().forEach(([tipo, x, y, n], b) => { for (let k = 0; k < n; k++) FERAS.push(fera(tipo, x + (k % 3) * 74 - (n > 1 ? 74 : 0), y + Math.floor(k / 3) * 60 + (k % 2) * 34, n > 1 ? { bando: 300 + b, lado: k % 2 ? 1 : -1 } : {})); });
// 26/12/2026: o bode-de-fenda, na Vila na Pedra. O primeiro está à venda; os outros dois são do curral
{ const novo = (dx, dy, ex) => { const f = fera('bode', CURRAL.x + dx, CURRAL.y + dy, { inimigo: false, raioP: 34, ela: false, ...ex }); f.dia0 = { ...f.casa }; FERAS.push(f); gente.push(f); return f; };
  CARGAS.push(novo(30, -10, { usa: 'carga', alcance: 140, carga: 'bode', dono: false, modo: 'segue', caidoT: 0, fome: 0, sede: 0, ferido: 0, grade: novaCarga('bode') })); novo(-110, 4, { curral: true }); novo(130, 14, { curral: true }); }
// 26/12/2026: os bichos de carga das cinco regiões vivas (vidas.js), sempre no fim
for (const [tipo, [x, y]] of Object.entries(CURRAIS)) { const f = fera(tipo, x, y, { inimigo: false, raioP: CARGA[tipo].raio * 0.8, ela: CARGA[tipo].ela, usa: 'carga', alcance: 150, carga: tipo, dono: false, modo: 'segue', caidoT: 0, fome: 0, sede: 0, ferido: 0, oleo: 0, grade: novaCarga(tipo) }); FERAS.push(f); gente.push(f); CARGAS.push(f); }
// 29/12/2026: a carreira solo (mestres em duelo, os três bichos grandes, os lugares fechados, a parede): solo.js
for (const k in UNICOS) FERAS.push(fera(k, 1000, 1000, { oculto: true }));   // sempre depois de todos: o save guarda os bichos pela ordem
{ const ja = new Set(gente); for (const f of FERAS) if (!ja.has(f)) gente.push(f); }   // só quem está em `gente` é desenhado: os bichos de longe (v73) e os três grandes ficavam invisíveis
const PAREDE_CASA = (() => { const [x, y] = CASA('casa').sala; M.coisas.push({ tipo: 'ponto', x: x + 232, y: y + 46, usa: 'paredeCasa', alcance: 70 }); return { x: x + 152, y: y - 16, sub: true, casa: true }; })();
const SOLO = criaSolo({ G, eu, R, dist, som, aviso, balao, abreFala, escolhas, bandidos, gente, cidadaos, npc, cid, feras: FERAS, coisas: [...M.terras.todas.filter(c => c.rgi === 'solo'), ...M.coisas.filter(c => c.rgi === 'solodentro')], perto: livrePerto, angDe, dirDe, ergue: EST.ergue, anda: (...a) => anda(...a), move: (...a) => move(...a),
  briga: () => [...bandidos, ...ferasBravas()].some(o => !o.caido && !o.oculto && !o.arena && o.ia === 'luta' && !!o.sub === !!eu.sub && dist(o, eu) < 850), cartaz: (t, s, k) => cartaz(t, s, k && urlRetrato(k)), fato: (...a) => PRO.fato(...a), treina, mudaFama, lembra: t => DES.lembra(t), naTela: o => naTela(o) && !!o.sub === !!eu.sub,
  daIt: it => { if (guardaIt(eu.corpo.grade, it)) largaChao(it.id, 1, it); }, da: (id, q) => { const s = guarda(eu.corpo.grade, id, q); if (s) largaChao(id, s); }, larga: (id, n, x, y) => largaChao(id, n, null, x, y), pesado: () => pesoTotal(eu.corpo) > cargaMax(eu.corpo) * 0.85,
  quieto: (c, dur, fim) => { eu.estado = 'abre'; eu.acao = { c, t: 0, dur, prox: 0.4, fim, quieto: true }; eu.vx = eu.vy = 0; }, gazua: (c, fim) => UTI.abreQuieto(c, 2.6, fim), entraCasa: id => { for (const o of amigos()) if (dist(o, eu) < 900) o.sub = false; entraCasa(id); }, nivel: k => tk(k) + 1, maquina: () => raca().maquina, sabeForja: () => sabe('forja', 1),
  passaTempo: m => passaTempo(m), grande: f => !!FERA[f.fera].grande, companhia: () => companhiaToda(), escuro: () => ehNoite(), derruba: (o, por) => derruba(o, por), cidade: p => cidadaos.includes(p), cao: () => CAO.dono && CAO.modo === 'segue' && dist(CAO, eu) < 600,
  hostis: () => bandidos.filter(b => !b.caido && !b.oculto && !b.arena && b.ia !== 'luta' && !b.dorme && !b.apagado && !amistoso(b) && !protegido(b)), paredes: () => (eu.sub ? [PAREDE_CASA] : !G.base || !G.base.b ? [] : G.base.b.pecas.filter(p => p.t === 'parede' && !(p.obra > 0))) });
// todo morador com folha própria usa a dele (os mestres das caravanas têm o nome no lugar da rota)
{
  const DE_QUEM = { sobrevivente: 'ferido', mestre_oeste: 'ubaldo', mestre_sal: 'cidalia', mestre_sul: 'quirino', guardaPF: 'guarda_pf', caravana: 'mestre_caravana' };
  for (const c of gente) { const id = DE_QUEM[c.id] || c.id; if (ARTE.COM_ARTE.has(id)) c.arte = id; }
  for (const c of gente) if (!c.arte && (c.fardo || c.id === 'caravaneiro')) c.arte = c.folha === 'escamado' ? 'caravaneiro' : c.folha === 'zuleica' ? 'carregadora' : 'carregador';
  for (const c of gente) if (c.guarda && / da Ferrugem$|do Forte$/.test(c.nome)) c.arte = 'guarda_ferrugem';
  passantes.forEach((c, i) => { c.arte = ['ferreiro', 'tecela', 'benzedeira', 'aguadeiro', 'oleiro', 'cantora', 'catador', 'anciao'][i]; });   // quem anda na rua: cada um com o ofício dele
  // quem luta: chefes e procurados têm a cara deles (CARA_DE, pelo nome); o resto do bando reveza três, e as Correntes, duas
  bandidos.forEach((b, i) => { b.arte0 = b.nome === 'Correntes' ? ['corrente_a', 'corrente_b'][i % 2] : ['bandido1', 'bandido2', 'bandido3'][i % 3]; caraDe(b); });
}
function falaGuilda(c) {
  const corpo = eu.corpo, pri = !G.avisou.odeteOi;
  if (G.fama('guilda') < -0.5) return abreFala(c.nome, ['A Guilda conta cada fardo, andarilho. E conta quem leva.', 'Aqui você não compra nem corda.'], EST.opcoesGuilda(() => falaGuilda(c)).some(Boolean) ? () => escolhas(c.nome, [...EST.opcoesGuilda(() => falaGuilda(c)), { txt: 'Até mais', f: () => {} }].filter(Boolean)) : undefined);
  G.avisou.odeteOi = 1;
  const lin = pri ? [raca().maquina ? 'Um Casco! Faz tempo que não vejo um que fala. Aqui na Guilda ninguém pergunta de onde você veio: só se paga.' : 'Posto da Guilda das Caravanas. Água pros bichos, forragem, óleo e corda. E bicho de carga, pra quem cansou de carregar tudo nas costas.', 'Sou a Odete. A Corcunda e a Garapa estão no estábulo. Só carregam: montar, ninguém monta.']
    : G.fama('guilda') >= 0.45 && G.dia % 2 ? ['Os mestres falam de você. Bem, até. Pra você, preço de casa.'] : [['A estrada pro sul é a do Cemitério de Naves. Lá tem sucata boa nos porões. E Casco que não gosta de visita.'], ['Bicho bem tratado anda o dia inteiro. Forragem e água, e não deixa a hiena chegar perto.'], ['Óleo eu tenho. Vem das naves, a gente filtra.']][G.dia % 3];
  const bicho = tipo => { const f = cargaDe(tipo), C = CARGA[tipo]; return !f.dono && { txt: 'Comprar ' + oBicho(f) + ' (' + extensoF(FAC.preco('guilda', C.preco)) + ' cunhas)', off: corpo.cunhas < FAC.preco('guilda', C.preco), porque: 'Faltam cunhas.', info: C.desc, f: () => compraCarga(tipo) }; };
  abreFala(c.nome, lin, () => escolhas(c.nome, [
    { txt: 'Negociar', f: () => abreLoja('guilda') },
    bicho('corcunda'), bicho('garapa'),
    raca().maquina && eu.vida < 0.95 && { txt: 'Pedir um conserto (vinte cunhas)', off: corpo.cunhas < 20, porque: 'Faltam cunhas.', f: () => { corpo.cunhas -= 20; consertaCasco(0.6); abreFala(c.nome, ['Meu pai consertava os Cascos da caravana. Aperta aqui, solda ali... pronto. Não é bonito, mas segura.']); } },
    ...EST.opcoesGuilda(() => falaGuilda(c)), ...DIN.opcoesOdete(() => falaGuilda(c)), ...FAC.opcoes('guilda', () => falaGuilda(c)), ...COMC.opcoes('guilda', () => falaGuilda(c)), ESC.opcao(() => falaGuilda(c)), ...MEMB.opcoes(c, 'odete', () => falaGuilda(c)), BAS.opcaoOdete(() => falaGuilda(c)),
    { txt: 'Conversar', f: () => prosa('odete', c.nome, () => falaGuilda(c)) },
    { txt: 'Até mais', f: () => {} },
  ].filter(Boolean)));
}
// o porão de uma nave do Cemitério: uma vez por dia por nave. Sucata boa, óleo e, nas duas primeiras, as peças de Casco
function revistaNave(c) {
  const corpo = eu.corpo, vis = G.naveVista = G.naveVista || {};
  if (vis[c.n] === G.dia) { aviso('Você já revirou esse porão hoje. Só sobrou ferrugem e areia.', 2.5); return; }
  vis[c.n] = G.dia;
  const got = [], da = (id, q = 1, txt) => { const sobra = guarda(corpo.grade, id, q); if (sobra) largaChao(id, sobra, null, c.x + entre(-40, 40), c.y + 40); got.push(txt); };
  da('sucata', 1 + (R() * 3 | 0), 'sucata');
  if (R() < 0.5) da('oleo', 1, 'uma lata de óleo');
  if (R() < 0.15) da('kitReparo', 1, 'um kit de reparo esquecido');
  const pecas = G.q.pecasNave || 0;
  if (c.n === 1 && !(pecas & 1)) { G.q.pecasNave = pecas | 1; da('bracoCasco', 1, 'um braço de Casco inteiro, de pistão e chapa'); }
  else if (c.n === 3 && !(pecas & 2)) { G.q.pecasNave = (G.q.pecasNave || 0) | 2; da('pernaCasco', 1, 'uma perna de Casco, de mola dura'); }
  som.achou(); aprende(['cemiterio', 'cascos']);
  aviso('No escuro do porão: ' + got.join(', ').replace(/, ([^,]*)$/, ' e $1') + '.', 4);
  for (let i = 0; i < 10; i++) G.brilhos.push({ x: c.x + entre(-60, 60), y: c.y - entre(20, 80), t: 0, v: entre(0.4, 0.8) });
}
// conserto do Casco: vida e ferimentos
function consertaCasco(k) {
  DES.cura();
  eu.vida = Math.min(1, eu.vida + k);
  FER.alivia(eu, k);
  som.achou(); G.flash = Math.max(G.flash, 0.1);
}
const VIAGEM = { tipo: null, de: null, para: null, acampa: null, prox: 90, perguntou: 0 };
const grupoDe = t => viajantes.filter(v => v.viajante === t);
function comecaViagem(forca) {
  const tipos = ['mascate', 'peregrino', 'peregrino'], tipo = forca || tipos[Math.floor(R() * tipos.length)];
  const meio = lugarAberto(eu, 900, 1500); if (!meio) { VIAGEM.prox = G.t + 60; return; }
  const a = R() * 6.283, ux = Math.cos(a), uy = Math.sin(a) * 0.7, L = 2600;
  const de = { x: clamp(meio.x - ux * L, 700, MW - 700), y: clamp(meio.y - uy * L, 700, MH - 700) }, para = { x: clamp(meio.x + ux * L, 700, MW - 700), y: clamp(meio.y + uy * L, 700, MH - 700) };
  Object.assign(VIAGEM, { tipo, de, para, acampa: null, paciencia: 14, perguntou: 0, fogoVisto: false });
  grupoDe(tipo).forEach((v, i) => Object.assign(v, { oculto: false, sub: false, x: de.x - ux * i * 70 + entre(-10, 10), y: de.y - uy * i * 70 + 25 * i, fila: i, vx: 0, vy: 0, estado: 'livre' }));
}
function fimDaViagem() { for (const v of viajantes) { v.oculto = true; if (G.fala && G.fala.quem === v.nome) fechaFala(); } VIAGEM.tipo = null; VIAGEM.acampa = null; VIAGEM.prox = G.t + entre(150, 330); }
// você chegou perto a pé: eles param, olham para você e esperam um pouco. Se ninguém fala nada, seguem viagem
function espereiVoce(grupo, dt) {
  const d = Math.min(...grupo.map(v => dist(v, eu))), perto = d < 190 && !eu.sub && !eu.caido && !bandidos.some(b => b.ia === 'luta' && !b.caido && dist(b, eu) < 900);
  if (d > 600) VIAGEM.paciencia = 14;
  if (!perto || VIAGEM.paciencia <= 0) return false;
  VIAGEM.paciencia -= dt; return true;
}
function passoViajantes(dt) {
  if (!VIAGEM.tipo) { if (G.t > VIAGEM.prox && !eu.sub && hora() >= 6 && hora() < 19 && !G.torm) comecaViagem(); return; }
  const grupo = grupoDe(VIAGEM.tipo), lider = grupo[0], noite = hora() >= 21 || hora() < 5;
  // de noite, o grupo acampa onde estiver; de manhã, apaga o fogo e segue
  if (noite && !VIAGEM.acampa) VIAGEM.acampa = { x: Math.round(lider.x + 60), y: Math.round(lider.y + 40) };
  if (!noite && VIAGEM.acampa) VIAGEM.acampa = null;
  const fala = grupo.some(G.falando) || espereiVoce(grupo, dt);
  for (const v of grupo) {
    if (fala || G.torm > 0.5) { anda(v, 0, 0, dt); move(v, dt); continue; }   // parados conversando, ou de costas para a tempestade
    let tx, ty;
    if (VIAGEM.acampa) { const k = v.fila * 2.1; tx = VIAGEM.acampa.x + Math.cos(k) * 90; ty = VIAGEM.acampa.y + Math.sin(k) * 55; }
    else if (v === lider) { tx = VIAGEM.para.x; ty = VIAGEM.para.y; }
    else { const f = grupo[v.fila - 1]; tx = f.x - Math.sign(VIAGEM.para.x - VIAGEM.de.x) * 60; ty = f.y + 12; }
    const dx = tx - v.x, dy = ty - v.y, d = Math.hypot(dx, dy), vel = v === lider || VIAGEM.acampa ? 58 : d > 140 ? 74 : 58;
    if (d > 16) anda(v, dx / d * vel, dy / d * vel * 0.78, dt); else { anda(v, 0, 0, dt); if (VIAGEM.acampa) { v.ang = angDe(VIAGEM.acampa.x - v.x, VIAGEM.acampa.y - v.y); v.dir = dirDe(v.ang); } }
    move(v, dt);
    if (v.anda && R() < dt * 2) (G.rastros = G.rastros || []).push({ x: Math.round(v.x + entre(-8, 8)), y: Math.round(v.y), t0: agoraDia(), ang: Math.atan2(v.vx, v.vy) });
  }
  if (G.rastros && G.rastros.length > 900) G.rastros.splice(0, G.rastros.length - 900);
  if (!VIAGEM.acampa && dist(lider, VIAGEM.para) < 60) fimDaViagem();
  else if (dist(lider, eu) > 6000) fimDaViagem();
}
// luzes dos viajantes: lampião na mão de noite, e a fogueira do acampamento (que se vê de longe)
function luzesViajantes(l, esc) {
  if (!VIAGEM.tipo) return;
  if (VIAGEM.acampa) l.push({ x: VIAGEM.acampa.x, y: VIAGEM.acampa.y - 30, r: 520 * (1 + Math.sin(G.t * 11) * 0.04), cor: [255, 140, 50] });
  else if (esc > 0.3) for (const v of grupoDe(VIAGEM.tipo)) if (!v.oculto) l.push({ x: v.x + 14, y: v.y - 90, r: 240, cor: [255, 200, 110], chama: true });
}
function desenhaAcampamento(a) {
  const p = cen.pecas.fogueira; g.drawImage(IMG.fogueira, Math.round(a.x - p.pe[0]), Math.round(a.y - p.pe[1]));
  desenhaFogo({ x: a.x, y: a.y });
}
// o rastro: marcas fundas e juntas, de gente carregada; somem em um dia (ou na tempestade)
function desenhaRastros(visivel) {
  if (!G.rastros || eu.sub) return;
  const agora = agoraDia();
  for (const r of G.rastros) {
    const idade = agora - r.t0; if (idade > 1 || !visivel(r)) continue;
    g.globalAlpha = 0.42 * (1 - idade); g.fillStyle = r.bicho ? '#8a6a44' : '#7a5e3c';
    const x = Math.round(r.x), y = Math.round(r.y);
    if (r.bicho) { g.fillRect(x - 2, y, 2, 2); g.fillRect(x + 2, y - 1, 2, 2); g.fillRect(x, y - 3, 2, 2); }
    else { g.fillRect(x - 3, y - 1, 5, 3); g.fillRect(x + Math.round(Math.sin(r.ang) * 9) - 2, y + Math.round(Math.cos(r.ang) * 5), 5, 2); }
  }
  g.globalAlpha = 1;
}
function apagaRastros(k) { if (G.rastros) for (const r of G.rastros) r.t0 -= k; for (const t of G.trilhas || []) t.t0 -= k; }
// conversas
function falaViajante(c) {
  const corpo = eu.corpo, tchau = { txt: 'Até mais', f: () => {} };
  if (c.id === 'caravaneiro') return abreFala(c.nome, [['A caravana não para. Fala com o mestre, lá na frente.'], ['Sal pra Vila do Trilho, sucata pra cá. Ida e volta, a vida toda.'], ['Cuidado com as hienas. Elas seguem a gente por dias.']][G.t % 3 | 0]);
  if (c.id === 'caravana') {
    abreFala(c.nome, VIAGEM.acampa ? ['Senta perto do fogo, andarilho. De noite, ninguém anda sozinho por aqui.'] : ['Andarilho. A caravana segue, mas dá pra trocar uma palavra.'], () => escolhas(c.nome, [
      { txt: 'Comprar água (duas cunhas)', off: corpo.cunhas < 2, f: () => { corpo.cunhas -= 2; som.moeda(); eu.need.sede = 0; corpo.agua = Math.max(corpo.agua || 0, aguaMax(corpo)); abreFala(c.nome, [raca().maquina ? 'Água pra esfriar a chapa? Tá bom, a cunha é a mesma.' : 'Água de cisterna, limpa. Bebe devagar.']); } },
      !VIAGEM.perguntou && { txt: 'Perguntar o caminho', f: () => {
        VIAGEM.perguntou = 1;
        const visto = (x, y) => G.visto[Math.floor(y / CEL) * GW + Math.floor(x / CEL)];
        const l = Object.entries(LUGAR).filter(([id, l]) => id !== 'tuneis' && !visto(l.x, l.y)).sort((a, b) => dist(a[1], eu) - dist(b[1], eu))[0];
        if (l) { descobre(G.visto, l[1].x, l[1].y, 600); abreFala(c.nome, ['Já passamos por ' + l[1].nome + '. Fica pra lá. Marca aí no seu mapa.']); }
        else abreFala(c.nome, ['Você já conhece o deserto melhor que eu, pelo jeito.']);
      } },
      { txt: 'Ouvir as notícias da estrada', f: () => abreFala(c.nome, boato()) },
      tchau,
    ]));
    return;
  }
  if (c.id === 'mascate') {
    abreFala(c.nome, [['Mascate do deserto, a seu dispor! Tudo que cabe no fardo, eu vendo.'], ['Olha só quem apareceu. Comprando ou vendendo?'], ['Preço de estrada: um pouco mais caro, mas está aqui, não lá.']][G.dia % 3], () => escolhas(c.nome, [
      { txt: 'Ver o fardo', f: () => { if (!G.lojas.mascate) abasteceLojas(); abreLoja('mascate'); } },
      MEMB.ajudaDeEstrada(c, () => falaViajante(c)),
      { txt: 'Perguntar da água do deserto', f: () => abreFala(c.nome, VAZ.daAgua([0, 1, 2])) },
      { txt: 'Ouvir as notícias da estrada', f: () => abreFala(c.nome, boato()) },
      tchau,
    ].filter(Boolean)));
    return;
  }
  if (c.id === 'peregrino' && G.rep.peregrinos < -0.5) return abreFala(c.nome, ['...'], undefined);
  if (c.id === 'peregrino') {
    const PERE = [['Vou para a Torre. Todo peregrino vai, um dia.', 'O rádio do ônibus chama a gente. Você não ouve? Escuta de madrugada.'], ['Quando as duas luas ficam cheias, o deserto acorda. Não durma no aberto.'], ['Antes da areia havia mar. Os cascos de barco que a tempestade descobre não mentem.']];
    const linhaP = raca().maquina && !G.avisou.peregrinoCasco ? (G.avisou.peregrinoCasco = 1, ['Um Casco acordado, andando no sol...', 'Os mensageiros voltaram. A Torre mandou você, não foi? Não precisa dizer. Eu sei.']) : PERE[(G.conversa.peregrino = (G.conversa.peregrino || 0) + 1) % PERE.length];
    abreFala(c.nome, linhaP, () => escolhas(c.nome, [
      { txt: 'Pedir uma bênção', off: G.bencao === G.dia, porque: 'Uma bênção por dia.', f: () => { G.bencao = G.dia; som.achou();
        if (raca().maquina) { abreFala(c.nome, ['Reza não solda chapa, eu sei. Mas que o sal te poupe e a sombra te ache.'], () => aviso('A chapa continua amassada, mas a fala do peregrino fica com você.', 3)); return; }   // v50: o Casco só sara com conserto
        eu.vida = Math.min(1, eu.vida + 0.25); eu.sangra = 0; abreFala(c.nome, ['Que o sal te poupe e a sombra te ache.'], () => aviso('Você se sente mais inteiro.', 2.5)); } },
      { txt: 'Dividir a sua água', off: !(tem(corpo, 'cantil') && corpo.agua > 0) || G.aguaPere === G.dia, porque: G.aguaPere === G.dia ? 'Ele já bebeu hoje.' : 'Seu cantil está vazio.', f: () => { corpo.agua--; G.aguaPere = G.dia; som.bebe(); mudaFama('peregrinos', 0.18); abreFala(c.nome, ['Quem divide água no deserto divide o caminho.', 'Vou dizer o seu nome na Torre.']); } },
      G.rep.peregrinos >= 0.45 && { txt: 'Perguntar o que ele viu pelo caminho', f: () => {
        const visto = (x, y) => G.visto[Math.floor(y / CEL) * GW + Math.floor(x / CEL)], l = Object.entries(LUGAR).filter(([id, l]) => id !== 'tuneis' && !visto(l.x, l.y)).sort((a, b) => dist(a[1], eu) - dist(b[1], eu))[0];
        if (l) { descobre(G.visto, l[1].x, l[1].y, 700); abreFala(c.nome, ['Passei por ' + l[1].nome + '. Dá aqui o seu mapa, que eu risco.']); } else abreFala(c.nome, ['O que falta ver não está no mapa.']); } },
      tchau,
    ]));
  }
}
function passoPassantes(dt) {
  const fora = hora() < 6 || hora() >= 21 || IMS.abriga();
  for (const p of passantes) {
    if (IMS.recolhe(p, fora, dt, { vel: IMS.abriga() ? 120 : 62 })) continue;   // v58: entra e sai pela porta; na tempestade, corre
    if (Math.hypot(p.x - eu.x, p.y - eu.y) > 2200) continue;
    if (G.falando(p)) { anda(p, 0, 0, dt); move(p, dt); continue; }
    if (!p.alvo) {
      const viz = ESQUINAS.filter(([x, y]) => (Math.abs(x - p.x) < 40 || Math.abs(y - p.y) < 40) && Math.hypot(x - p.x, y - p.y) > 60);
      const e = (viz.length ? viz : ESQUINAS)[R() * (viz.length || ESQUINAS.length) | 0];
      p.alvo = { x: e[0] + entre(-25, 25), y: e[1] + entre(-15, 15) };
    }
    const dx = p.alvo.x - p.x, dy = p.alvo.y - p.y, d = Math.hypot(dx, dy);
    if (p.espera > 0) { p.espera -= dt; anda(p, 0, 0, dt); }
    else if (d < 14) { p.alvo = null; p.espera = R() < 0.4 ? entre(2, 7) : 0; anda(p, 0, 0, dt); }
    else anda(p, dx / d * 52, dy / d * 52 * 0.78, dt);
    move(p, dt);
  }
}

const viaBalcao = C => { const x = C.sala[0] + Math.min(C.sala[2] - 24, C.sala[2] / 2 + 245), y = C.sala[1]; return [{ x, y: y + 108 }, { x, y: y + 225 }]; };   // quem atende dá a volta no balcão
function passoMoradores(dt) {
  const aberto = hora() >= 6 && hora() < 20;
  if (!cidadao('cobrador').caido) { const n = cidadao('cobrador'), vem = !ARC.semCobrador() && G.dia % 3 === 2 && hora() >= 8 && hora() < 17;
    n.posto = n.posto || { x: n.x, y: n.y };
    if (vem && G.sinoDia !== G.dia) { G.sinoDia = G.dia; if (dist(eu, n.posto) < 3000 && !eu.sub) IMS.sinal('sino', 'Um sino toca no portal: o Cobrador do Dízimo chegou.', n.posto, null, 'sino'); }
    IMS.recolhe(n, !vem, dt, { porta: { x: n.posto.x + 60, y: n.posto.y - 760 }, vel: 66, posto: true });
    if (vem && !G.fala && !G.menu && !PN.aberto && G.q.olhouDia !== G.dia && Math.hypot(eu.x - n.x, eu.y - n.y) < 170 && contrabando().length) {   // passou perto com contrabando: metade das vezes ele para você
      G.q.olhouDia = G.dia; if (R() < 0.5) revistaCobrador(n);
    } }
  for (const n of cidadaos) if (n.horario) {
    const ab = hora() >= 6 && hora() < 21;
    const C = casaEm(n.x, n.y); IMS.recolhe(n, !ab, dt, { porta: C ? { x: C.sala[0] + C.sala[2] / 2, y: C.sala[1] + C.sala[3] - 16 } : null, posto: true, via: C && viaBalcao(C) });
  }
  if ((Math.hypot(eu.x - BAR.x, eu.y - BAR.y) < 520 || (eu.sub && casaEm(eu.x, eu.y) === CASA('bar'))) && !G.fala && (G.prosaBar = (G.prosaBar ?? 4) - dt) < 0) {
    G.prosaBar = 7 + R() * 6;
    const quem = cidadaos.filter(n => !n.oculto && !n.horario && !n.passante && CONVERSA_BAR[n.id] && noBar(n) && !!n.sub === !!eu.sub), n = quem[R() * quem.length | 0];
    if (n) { const l = CONVERSA_BAR[n.id].filter(t => ehNoite() || !/^Noite/.test(t)); balao(n, l[R() * l.length | 0], 3.4, 0); }
  }
  for (const n of cidadaos) if (!n.oculto && !n.passante && !n.contratado && !n.indo && !n.volta && !naCadeira(n) && !n.caido && !n.gesto && !n.atado && !(n.costas && eu.agachado) && Math.hypot(eu.x - n.x, eu.y - n.y) < 300) { n.ang = angDe(eu.x - n.x, eu.y - n.y); n.dir = dirDe(n.ang); }
  for (const n of [zuleica, celeste]) {
    IMS.recolhe(n, !aberto, dt, n === zuleica ? { porta: { x: porta.x, y: porta.y }, posto: true } : { porta: { x: LUGAR.cisterna.x - 40, y: LUGAR.cisterna.y + 36 } });
  }
  const c = celeste;
  if (!c.oculto && !c.indo && !G.fala && !PN.aberto) {
    const [tx, ty] = c.rotina[c.prox], dx = tx - c.x, dy = ty - c.y, d = Math.hypot(dx, dy);
    if (d > 6) anda(c, dx / d * 40, dy / d * 40 * 0.78, dt);
    else { anda(c, 0, 0, dt); c.espera -= dt; if (c.espera <= 0) { c.prox = (c.prox + 1) % c.rotina.length; c.espera = 25 + R() * 30; } }
    move(c, dt);
  }
  for (const n of [zuleica, celeste, armeiro, ...guardas]) if (!n.anda && !n.oculto && Math.hypot(eu.x - n.x, eu.y - n.y) < 380) { n.ang = angDe(eu.x - n.x, eu.y - n.y); n.dir = dirDe(n.ang); }
}

// ---------- coisas no chão (o que você larga e as flechas que erram) ----------
// um barulho no mundo: bandidos por perto vão ver de onde veio
function barulho(x, y, raio) {
  if (CAN.dentro(x, y)) raio *= 1.6;   // v56: o paredão devolve o som
  raio *= 1 - 0.45 * VER.chove();   // v62: a chuva abafa
  CAN.barulho(x, y, raio); NOR.barulho(x, y, raio);
  for (const b of bandidos) if (!b.caido && !b.oculto && !['escolta', 'estrada', 'patrulha'].includes(b.grupo) && b.ia === 'ronda' && Math.hypot(b.x - x, b.y - y) < raio) {
    if (b.dorme && sabe('furtivo', 2) && Math.hypot(eu.x - x, eu.y - y) < 200) continue;   // v67: o seu barulho não acorda ninguém
    if (b.dorme) { b.dorme = false; b.acordado = true; if (!G.avisou.acordou) { G.avisou.acordou = 1; aviso('O barulho acordou alguém!', 2.5); } }
    b.alvo = { x: x + entre(-60, 60), y: y + entre(30, 70) }; b.espera = 6;
  }
  G.barulho = { x, y, t: 0.4 };
}
function largaChao(id, q = 1, it = null, x = eu.x + entre(-20, 20), y = eu.y + entre(4, 20)) {
  if (it && ITENS[it.id]) id = it.id;   // a lendária do Brasa vinha com o nome dela, que não é item, e o jogo se perdia perto dela
  const unico = it && (it.rar || !ITENS[id].max);
  const junto = !unico && G.noChao.find(c => c.id === id && !c.it && ITENS[id].max && Math.hypot(c.x - x, c.y - y) < 40);
  if (junto) junto.q += q; else G.noChao.push(unico ? { id, q, x, y, it } : { id, q, x, y });
}
// ---------- o que dá para fazer por perto ----------
function interativos() {
  if (DES.preso()) return [DES.interativo()];
  const l = [];
  for (const c of M.coisas) if (c.usa && !c.oculto && !(c.usa === 'sucata' && c.vazioDia >= 0) && !(c.usa === 'veio' && c.carga <= 0) && !(c.usa === 'furto' && (escuridao() < 0.55 || c.furtadoDia === G.dia)) && !(c.usa === 'galho' && c.galhoDia === G.dia) && !(c.usa === 'colhe' && (G.colheu[c.x + ',' + c.y] || 0) > G.dia) && !(c.usa === 'tamareira' && c.colheuDia === G.dia) && !(c.usa === 'esqueleto' && G.q.chave) && !(c.usa === 'jaulaT' && G.q.escamados === 2) && c.usa !== 'lenhaFogo' && !(c.usa === 'bomba' && c.parada)) l.push(c);
  l.push(...FOG.interativos());   // 26/12: toda fogueira cozinha, até a de quem está viajando (fogos.js)
  l.push(...VID.interativos(), ...COB.interativos(), ...VPE.interativos(), ...CAT.interativos(), ...achadosPerto(), ...EST.interativos(), ...ARC.interativos(), ...VER.interativos(), ...BAS.interativos(), ...UTI.interativos(), ...HAB.interativos(), ...PRO.interativos(), ...RIV.interativos(), ...VAZ.interativos());
  for (const n of [zuleica, celeste, armeiro, ...guardas, ...patrulhaF, ...EMB.patrulha.filter(g => !g.oculto), ...DON.guardas, ...cidadaos]) if (!n.oculto && !n.caido) l.push(n);
  if (!CAO.caido) l.push(CAO);
  for (const f of CARGAS) if (!f.caido && !f.oculto && !!f.sub === !!eu.sub) l.push(f);
  for (const j of NOSSOS) if (j.foi && !eu.sub) l.push(j);
  for (const j of soltos()) if (!j.caido && j.estado === 'livre' && !bandidos.some(b => b.ia === 'luta' && !b.caido)) l.push(j);
  if (zuleica.oculto) l.push(porta);
  for (const b of bandidos) if ((b.caido || b.apagado) && !b.revistado && !b.oculto) l.push({ x: b.x, y: b.y, usa: 'revistar', alcance: 95, ref: b });
  for (const b of bandidos) if (BOL.resto(b)) l.push({ x: b.x - 6, y: b.y - 4, usa: 'restoB', alcance: 95, ref: b });   // o que você deixou nos bolsos dele
  l.push(...ESC.interativos());
  for (const b of bandidos) if (b.procurado && b.caido && b.morreuT == null && !b.oculto && !b.carregado && !eu.carrega && CAR.recebe(b)) l.push({ x: b.x, y: b.y, usa: 'entregar', alcance: 95, ref: b });
  for (const c of G.noChao) l.push({ x: c.x, y: c.y, usa: 'chao', alcance: 70, ref: c });
  if (MEMB.arrasta(eu)) l.push({ x: eu.x, y: eu.y, usa: 'grita', alcance: 60 });
  return l;
}
function pertoDe() {
  let melhor = null, md = 1e9;
  for (const c of interativos()) {
    // galho, folha e fogueira cedem para qualquer pessoa ou coisa por perto; coisas no chão (a esteira) cedem para quem está em pé do lado; o Sarko e o cachorro, que andam colados, vêm depois de tudo
    const bonus = c?.nosso || c.contratado || (c === CAO && CAO.dono) || (c.carga && c.dono) ? 400 : c.usa === 'escoltaG' ? 400 : c.usa === 'grita' ? 900 : c.usa === 'restoB' ? 70 : c.passante ? 150 : c.usa === 'galho' || c.usa === 'colhe' ? 170 : c.usa === 'fogueira' ? 120 : c.chao ? 60 : 0, d = Math.hypot(c.x - eu.x, (c.y - eu.y) * 1.6);
    if (d < c.alcance + (c.usa === 'sucata' ? 20 : 0) && d + bonus < md) { md = d + bonus; melhor = c; }
  }
  return melhor;
}
const textoRevista = c => c.ref.boss === 'capataz' ? 'Revistar o Capataz' : c.ref.chefe ? 'Revistar o Brasa' : c.ref.procurado || c.ref.cacado || c.ref.papel === 'marcado' ? 'Revistar ' + c.ref.nome : c.ref.grupo === 'escolta' ? 'Revistar a escolta' : CIN.tira(c.ref) ? 'Revistar o soldado' : ARC.tira(c.ref) ? 'Revistar a guarda' : VER.tira(c.ref) ? (c.ref === VER.dona ? 'Revistar a Dona Serra' : 'Revistar o serrador') : c.ref.grupo === 'correntes' || c.ref.grupo === 'patrulha' ? 'Revistar o homem das Correntes' : c.ref.grupo === 'raspagem' ? 'Revistar o raspador' : c.ref.grupo === 'cascos' ? 'Desmontar o Casco' : 'Revistar o bandido';
function textoDica(c) {
  if (c.usa === 'grita') return 'Gritar por ajuda'; if (c.usa === 'escoltaG') return 'Falar com a escolta'; if (c.usa === 'restoB') return 'Ver o que ficou nos bolsos';
  if (c.usa === 'revistar') return (BOL.dica(c.ref) || textoRevista(c)) + ' (segure: escolher)';
  const doVerde = CAT.rotulo(c) || VER.rotulo(c) || BAS.rotulo(c) || DUN.rotulo(c) || NOR.rotulo(c) || UTI.rotulo(c) || PRO.rotulo(c) || RIV.rotulo(c) || SEG.rotulo(c) || VAZ.rotulo(c) || BIO.rotulo(c) || VPE.rotulo(c) || VID.rotulo(c) || COB.rotulo(c) || COMC.rotulo(c) || FAC.rotulo(c) || SOLO.rotulo(c); if (doVerde) return doVerde;
  const encher = aguaMax(eu.corpo) > 0 && eu.corpo.agua < aguaMax(eu.corpo);
  switch (c.usa) {
    case 'poco': return c.seco ? 'Olhar dentro do poço' : encher ? 'Beber e encher o cantil' : 'Beber água do poço';
    case 'torneira': return encher ? 'Beber e encher o cantil' : 'Beber água da torneira';
    case 'escadaria': return 'Subir a escadaria';
    case 'fonteA': return 'Beber da fonte';
    case 'carroA': return 'Beber da torneira';
    case 'banho': return 'Entrar na água';
    case 'nuca': case 'nucaH': return 'Uma pancada na nuca';
    case 'portao': return c.qual === 'forte' && CIN.noPatio() || c.qual === 'arca' && ARC.noArca() ? 'Sair pelo portão' : 'Bater no portão';
    case 'rombo': return eu.agachado ? 'Passar pelo buraco' : 'O buraco no muro (só dá para passar agachado)';
    case 'cadeiraF': return 'Encostar a mão na cadeira';
    case 'ninho': return CAN.comOvo() ? 'Mexer no ninho' : 'Pegar um ovo';
    case 'sucata': return 'Catar sucata';
    case 'achado': return ACH[c.a.tipo].dica + (c.a.tipo === 'cofre' && !tem(eu.corpo, 'picareta') ? ' (precisa de picareta)' : '');
    case 'destroco': return c.d.f > 0 ? 'Revirar os destroços' : 'Olhar os destroços';
    case 'jaula': return tem(eu.corpo, 'picareta') ? 'Arrebentar o cadeado com a picareta' : 'Forçar o cadeado da jaula';
    case 'joca': return 'Falar com o ' + c.nome;
    case 'furto': return 'Furtar o caixote';
    case 'fogueira': return temCru() ? 'Assar carne na fogueira' : 'Mexer na fogueira';
    case 'galho': return 'Quebrar galhos secos';
    case 'colhe': return COLHE[c.oque].verbo + (c.oque === 'madeira' && !laminaBoa() ? ' (precisa de uma lâmina)' : '');
    case 'cao': return CAO.dono ? 'Chamar o Biscoito' : ['carneBichoAssada', 'carneAssada', 'carne', 'espeto', 'carneBicho', 'carneCrua'].some(id => conta(eu.corpo.grade, id) > 0) ? 'Dar carne ao cachorro' : 'Chamar o cachorro';
    case 'lenhaFogo': return 'Pôr mais lenha na fogueira';
    case 'carga': return c.dono ? 'Falar com ' + oBicho(c) : 'Olhar ' + oBicho(c) + ' da Guilda';
    case 'nave': return G.naveVista && G.naveVista[c.n] === G.dia ? 'O porão da nave (já revirado hoje)' : 'Entrar no porão da nave';
    case 'mural': return 'Ler o mural de contratos';
    case 'veio': return MINERIO[c.min].verbo + (tem(eu.corpo, 'picareta') ? '' : ' (precisa de picareta)');
    case 'esteira': return 'Dormir na esteira';
    case 'casa': return temCasa() ? 'Entrar em casa' + (G.casa.dono ? '' : ' (aluguel vence ' + diasEmPalavra(G.casa.ate - G.dia) + ')') : G.casa ? 'A porta azul (aluguel vencido)' : 'Ler a placa da porta azul';
    case 'ferramentas': return 'Pegar a caixa de ferramentas';
    case 'zuleica': return 'Falar com a Zuleica';
    case 'celeste': return 'Falar com a Dona Celeste';
    case 'armeiro': return 'Falar com o Mestre Ruço';
    case 'guarda': return 'Falar com o guarda';
    case 'cidadao': return 'Falar com ' + (DICA[c.id] || c.nome);
    case 'porta': return 'Bater na porta do ônibus';
    case 'lago': return encher ? 'Beber e encher o cantil no ' + (c.fundo ? 'lago' : 'oásis') : 'Beber água do ' + (c.fundo ? 'lago' : 'oásis');
    case 'tamareira': return 'Colher tâmaras';
    case 'esqueleto': return 'Revistar o esqueleto';
    case 'tunel': return 'Descer para os túneis';
    case 'corda': return c.sobe ? 'Subir a escada de corda' : 'Descer a escada de corda';
    case 'jarro': return 'O jarrão de água';
    case 'nascente': return G.fendas.canta ? (encher ? 'Beber e encher o cantil' : 'Beber da água que canta') : 'Olhar a água';
    case 'bomba': return 'Fechar o registro da bomba';
    case 'pousoCama': return 'Dormir na cama de sal';
    case 'entrar': return c.casa === 'copa' ? 'Subir a escada de corda' : 'Entrar: ' + CASA(c.casa).nome;
    case 'sair': return c.casa === 'copa' ? 'Descer da árvore' : 'Sair para a rua';
    case 'cela': return 'Olhar em volta da jaula';
    case 'bauPreso': return 'Abrir o baú dos guardas';
    case 'cama': return 'Dormir na cama';
    case 'bauCasa': return 'Abrir o baú';
    case 'bancadaCasa': return raca().maquina ? 'Usar a bancada (afiar e consertar)' : 'Usar a bancada (afiar as armas)';
    case 'subir': return 'Subir a escada para a estação';
    case 'jaulaT': return G.q.capataz >= 2 ? 'Abrir as jaulas com a chave do Capataz' : 'Olhar o cadeado da jaula';
    case 'cofre': return G.q.ancora >= 4 ? 'O cofre do trem (vazio)' : 'Abrir o cofre do trem';
    case 'quadro': return 'Ler o Quadro do Ponto Final';
    case 'entregar': return 'Entregar o ' + c.ref.nome + ' aos guardas';
    case 'chao': return 'Pegar ' + ITENS[c.ref.id].nome.toLowerCase();
  }
  return '';
}
function usa(c) {
  const corpo = eu.corpo; 
  if (c.usa === 'grita') return MEMB.grita(); if (c.usa === 'restoB') return BOL.mostra(c.ref); if (c.usa === 'escoltaG') return ESC.fala(c);
  if (c.usa === 'cela') return DES.olha();
  if (c.usa === 'bauPreso') return DES.abreBau(c);
  if (c.usa === 'ninho') return CAN.usa();
  if (CAT.usa(c)) return; if (c.nome) SAB.vaiFalar(c.nome);   // o ofício se conta a quem ele aceita ouvir; quem está magoado já respondeu na linha de cima
  if (VER.usa(c) || BAS.usa(c) || DUN.usa(c) || NOR.usa(c) || UTI.usa(c) || PRO.usa(c) || RIV.usa(c) || SEG.usa(c) || VAZ.usa(c) || BIO.usa(c) || VPE.usa(c) || COB.usa(c) || VID.usa(c) || COMC.usa(c) || FAC.usa(c) || SOLO.usa(c)) return;
  if (c.usa === 'rombo') return CIN.rombo();
  if (c.usa === 'cadeiraF') return CIN.cadeira();
  if (c.usa === 'portao' && c.qual === 'forte') return CIN.portao();
  if (c.usa === 'escadaria') return ARC.escadaria();
  if (c.usa === 'fonteA') return ARC.fonte();
  if (c.usa === 'carroA') return ARC.agua();
  if (c.usa === 'banho') return ARC.banho();
  if (c.usa === 'nuca') return ARC.nuca(c.ref);
  if (c.usa === 'nucaH') return HAB.nuca(c.ref);
  if (c.usa === 'portao') return ARC.portao();
  if (c.seco) { som.nao(); aviso('Só areia lá no fundo.', 2); }
  else if (c.usa === 'poco' || c.usa === 'torneira' || c.usa === 'lago') {
    if (c.x !== undefined && Math.hypot(c.x - eu.x, c.y - eu.y) > 4) { eu.ang = angDe(c.x - eu.x, c.y - eu.y); eu.dir = dirDe(eu.ang); }
    gesto('bebe', () => { eu.need.sede = 0; G.avisou.sede = 0;
    const encheu = corpo.agua < aguaMax(corpo); VAZ.enche(corpo.grade); if (encheu) corpo.agua = aguaMax(corpo);
    aviso(raca().maquina ? 'Você joga água na chapa quente. Ela chia e esfria.' + (encheu ? ' E enche o cantil.' : '') : encheu ? 'Você bebe e enche o cantil até a boca.' : 'Você bebe até a garganta parar de arder.'); });
  } else if (c.usa === 'sucata') { eu.estado = 'cata'; eu.acao = { c, t: 0, dur: 1.5, gesto: 'terra' }; eu.vx = eu.vy = 0; }
  else if (c.usa === 'achado') {
    if (c.a.tipo === 'monte' && !tem(eu.corpo, 'pa')) { som.nao(); aviso('Alguém enterrou alguma coisa fundo aqui. Com a mão, não chega.', 3); return; }
    if (c.a.tipo === 'cofre' && !tem(eu.corpo, 'picareta')) { som.nao(); aviso('A tampa de ferro está presa na areia dura. Só com uma picareta.', 3); return; }
    eu.estado = 'cata'; eu.acao = { c, t: 0, dur: ACH[c.a.tipo].dur, gesto: { monte: 'cava', cofre: 'pica' }[c.a.tipo] || 'terra' }; eu.vx = eu.vy = 0;
  }
  else if (c.usa === 'destroco') EST.reviraDestroco(c.d);
  else if (c.usa === 'jaula' && EMB.jaula(c)) {}   // o Covil deixou você entrar: a jaula é assunto do Cascalho
  else if (c.usa === 'jaula') {
    eu.estado = 'abre'; eu.acao = { c, t: 0, dur: tem(corpo, 'picareta') ? 2.2 : 4.5, prox: tem(corpo, 'picareta') ? 0.45 : 0.3, gesto: tem(corpo, 'picareta') ? 'pica' : null }; eu.vx = eu.vy = 0;
    if (!G.avisou.jaula) { G.avisou.jaula = 1; aviso('O cadeado range. Se tiver bandido acordado por perto, ele vai ouvir.', 3); }
  }
  else if (c.usa === 'joca') falaJoca(c);
  else if (c.usa === 'tamareira') {
    const n = 1 + (R() < 0.5 ? 1 : 0), sobra = guarda(corpo.grade, 'tamaras', n); if (sobra) largaChao('tamaras', sobra);
    c.colheuDia = G.dia; som.achou(); aviso(n > 1 ? 'Dois cachos de tâmara, doces e moles de maduras.' : 'Um cacho de tâmara. O resto os pássaros comeram.', 2.5);
  }
  else if (c.usa === 'esqueleto') {
    G.q.chave = 1; som.achou();
    if (guarda(corpo.grade, 'chaveEstacao', 1) > 0) largaChao('chaveEstacao', 1);
    aviso('Farda do Reino, botão de latão. No bolso, uma chave com a âncora gravada: a chave do cofre do trem.', 5);
    aprende('oasis');
    if (!G.q.ancora) setTimeout(() => aviso('Quem saberia de que porta é essa chave? Talvez alguém na Vila do Trilho.', 4), 5200);
  }
  else if (c.usa === 'tunel') entraTunel();
  else if (c.usa === 'entrar') entraCasa(c.casa);
  else if (c.usa === 'sair') saiCasa(c.casa);
  else if (c.usa === 'corda') usaCorda(c);
  else if (c.usa === 'jarro') falaJarro();
  else if (c.usa === 'nascente') usaNascente();
  else if (c.usa === 'bomba') paraBomba(c);
  else if (c.usa === 'pousoCama') dormePouso();
  else if (c.usa === 'subir') saiTunel();
  else if (c.usa === 'jaulaT') abreJaulas();
  else if (c.usa === 'cofre') abreCofre();
  else if (c.usa === 'quadro') falaQuadro();
  else if (c.usa === 'mural') falaMural();
  else if (c.usa === 'entregar') entregaProcurado(c.ref, CAR.recebe(c.ref));
  else if (c.usa === 'galho') {
    const n = 1 + (R() < 0.5 ? 1 : 0), sobra = BAS.PROD.recebe('lenha', n); if (sobra) largaChao('lenha', sobra); BAS.PROD.ajuda('lenha', c.x, c.y); if (R() < 0.07) { const s = ['semAlgodao', 'semErva'][R() * 2 | 0]; if (!BAS.PROD.recebe(s, 1)) aviso('Presa no galho seco, uma semente ainda viva.', 2.6); }
    c.galhoDia = G.dia; som.achou(); aviso(n > 1 ? 'Dois galhos secos, bons de queimar.' : 'Um galho seco. O resto está verde.', 2);
    if (!G.avisou.lenha) { G.avisou.lenha = 1; setTimeout(() => aviso('Com lenha dá para montar coisas. ' + (E.usaPad ? 'Segure ' : 'Aperte ') + tecla('B', 'Select') + ' para ver o que dá e o que falta.', 4.5), 2200); }
  }
  else if (c.usa === 'colhe') colhe(c);
  else if (c.usa === 'fogueira') FOG.menu(c);
  else if (c.usa === 'furto') {
    eu.estado = 'furta'; eu.acao = { c, t: 0, dur: UTI.gazua() ? 1.4 : 2.6, prox: 0.4 }; eu.vx = eu.vy = 0;
    if (!G.avisou.furto) { G.avisou.furto = 1; aviso('Agachado e sem lampião, os guardas te veem menos.', 3); }
  }
  else if (c.usa === 'veio') {
    if (!tem(corpo, 'picareta')) { som.nao(); aviso('Sem picareta, só dá para arranhar a pedra. O Mestre Ruço, na Ferrugem, vende uma.', 3.5); return; }
    if (eu.fol < 0.15) { som.nao(); aviso('Cansado demais para bater na pedra. Respire um pouco.', 2); return; }
    eu.estado = 'minera'; eu.acao = { c, t: 0, batida: 0, prox: 0.55 }; eu.vx = eu.vy = 0; eu.agachado = false;
    if (!G.avisou.minera) { G.avisou.minera = 1; aviso('Batendo na pedra. O barulho vai longe, e o minério pesa na mochila.', 3.5); }
  }
  else if (c.usa === 'esteira') dormirNaEsteira();
  else if (c.usa === 'casa') { if (temCasa()) entraCasa('casa'); else falaCasa(); }
  else if (c.usa === 'cama') dormir(true, true);
  else if (c.usa === 'bauCasa') abrePainel(ctxPainel, 'inventario', { nome: 'Baú da casa', grade: G.bau, bau: true });
  else if (c.usa === 'bancadaCasa') bancada('casa');
  else if (c.usa === 'ferramentas') {
    if (guarda(corpo.grade, 'ferramentas', 1) > 0) { aviso('Não cabe na mochila. Abra espaço.'); return; }
    c.oculto = true; G.caixaPega = true; som.achou();
    aviso(G.q.ferr ? 'A caixa da Zuleica! Agora é levar de volta inteira.' : 'Uma caixa de ferramentas vermelha. Alguém deve sentir falta.');
  } else if (c.usa === 'zuleica') falaZuleica();
  else if (c.usa === 'celeste') falaCeleste();
  else if (c.usa === 'armeiro') falaArmeiro();
  else if (c.usa === 'cidadao') { G.prosa = { c, t: 2.5 }; falaCidadao(c); }
  else if (c.usa === 'cao') falaCao();
  else if (c.usa === 'carga') falaCarga(c);
  else if (c.usa === 'nave') revistaNave(c);
  else if (c.usa === 'guarda') abreFala('Guarda da Ferrugem', DON.falaGuarda(c) || (G.fama('ferrugem') < -0.15 ? ['Tô de olho em você. Mão longe das caixas.'] : G.fama('ferrugem') > 0.45 ? ['Andarilho! Os bandidos do leste andam quietos por sua causa.', 'Passa, passa.'] : [['A Ferrugem protege quem paga. Quem não paga, a Ferrugem não vê.', 'Fala com o Mestre Ruço se quiser ferro de verdade.'], ['Anda direito por aqui, andarilho.']][c.n % 2]));
  else if (c.usa === 'porta') abreFala('Zuleica, lá de dentro', ['Tá fechado! Volta quando o sol nascer.']);
  else if (c.usa === 'revistar') BOL.toca(c.ref);   // um toque: pega tudo; segurar abre os bolsos (bolsos.js)
  else if (c.usa === 'chao') {
    const ch = c.ref;
    if (ITENS[ch.id].tipo === 'municao') for (const o of G.noChao.filter(o => o !== ch && !o.it && ITENS[o.id].tipo === 'municao' && !!o.sub === !!ch.sub && dist(o, ch) < 170)) { const s = guarda(corpo.grade, o.id, o.q); if (s) o.q = s; else G.noChao.splice(G.noChao.indexOf(o), 1); }   // flecha e faca: apanha de uma vez as que estão em volta
    if (UTI.pega(ch)) return;   // a boleadeira volta para a mão; a armação, para as costas
    if (ch.it && ITENS[ch.id].tipo === 'mochila' && !corpo.eq.mochila && trocaMochila(corpo, ch.it)) {   // sem mochila: já veste nas costas
      corpo.eq.mochila = ch.it; G.noChao.splice(G.noChao.indexOf(ch), 1); som.achou();
      aviso(nomeIt(ch.it) + ' nas costas. Agora cabe bem mais coisa.', 3.5); return;
    }
    const sobra = ch.it ? guardaIt(corpo.grade, ch.it) : guarda(corpo.grade, ch.id, ch.q);
    const onde = sobra >= ch.q && ch.it && armaNoCorpo(ch.it);
    if (sobra >= ch.q && !onde) { aviso('Não cabe na mochila.'); return; }
    ch.q = onde ? 0 : sobra; if (!ch.q) G.noChao.splice(G.noChao.indexOf(ch), 1);
    som.achou();
    if (ch.it && ch.it.lend) { G.lendas[ch.it.lend] = 1; G.flash = 0.35; aviso('Achou: ' + nomeIt(ch.it) + '. Uma arma lendária!', 4); }
  }
}
// a mochila encheu, mas a mão ou o lugar da segunda arma está livre: a arma vai para lá (true se foi)
function armaNoCorpo(it) {
  const eq = eu.corpo.eq, s = ITENS[it.id].tipo === 'arma' && ['arma1', 'arma2'].find(k => !eq[k]);
  if (!s) return false;
  eq[s] = it; return s;
}
// v56: o que o Verde e a Baía dão a quem se abaixa. Cada planta e cada concha demora uns dias para dar de novo (guardado no save).
const COLHE = {
  madreperola: { verbo: 'Procurar no coral', volta: 5, chance: 0.45, sim: 'No meio do coral morto, um brilho de todas as cores.', nao: 'Só casca partida e sal.' },
  madeira: { verbo: 'Cortar madeira', volta: 4, chance: 1, sim: 'Uma tábua boa, ainda molhada por dentro. Pesa.' },
  cacto: { verbo: 'Cortar o cacto', volta: 4 },
  remedio: { verbo: 'Tirar casca da moita', volta: 3, chance: 0.6, sim: 'Casca-amarga. O cheiro arde no nariz.', nao: 'Casca velha, seca demais para servir.' },
};
for (const c of new Set([...M.coisas, ...M.terras.todas])) if (c.nome === 'cacto' && !c.usa) Object.assign(c, { usa: 'colhe', oque: 'cacto', alcance: 105 });
const laminaBoa = () => ['espada', 'sabre', 'faca', 'picareta'].some(k => tem(eu.corpo, k));
function colhe(c) {
  const K = COLHE[c.oque], corpo = eu.corpo;
  if (c.oque === 'madeira' && !laminaBoa()) { som.nao(); aviso('Com a mão, só dá para arrancar folha.', 2); return; }
  if (c.oque === 'madeira' && eu.fol < 0.3) { som.nao(); aviso('Cansado demais para cortar. Respire um pouco.', 2); return; }
  for (const k in G.colheu) if (G.colheu[k] <= G.dia) delete G.colheu[k];
  G.colheu[c.x + ',' + c.y] = G.dia + K.volta;
  if (c.oque === 'madeira') { eu.fol = Math.max(0, eu.fol - 0.35); som.em(c.x).acerto(0.5, false); barulho(c.x, c.y, 420); VER.cortou(c); }
  if (c.oque === 'cacto') {   // com lâmina sai o miolo, que mata um pouco da sede; com a mão, um pedaço só, e o espinho cobra
    const lam = laminaBoa(), sobra = BAS.PROD.recebe('miolo', lam ? 2 : 1); if (sobra) largaChao('miolo', sobra);
    if (lam) som.em(c.x).acerto(0.3, true); else { eu.vida = Math.max(0.05, eu.vida - 0.03); som.nao(); }
    if (lam) BAS.PROD.ajuda('miolo', c.x, c.y); const broto = lam && R() < 0.22 && !BAS.PROD.recebe('semCacto', 1);
    treina('sobrevive', 0.12); aviso(sobra ? 'Não cabe na mochila. Ficou no chão.' : broto ? 'O miolo vem inteiro, e com ele um broto bom de plantar.' : lam ? 'O miolo vem inteiro, pingando.' : 'Sai um pedaço, e uns espinhos na mão. Com uma lâmina seria melhor.', 2.6); return;
  }
  if (R() > K.chance) { som.passo(false, false); aviso(K.nao, 1.8); return; }
  const sobra = BAS.PROD.recebe(c.oque, 1); if (sobra) largaChao(c.oque, sobra); BAS.PROD.ajuda(c.oque, c.x, c.y);
  som.achou(); treina('sobrevive', 0.12); aviso(sobra ? 'Não cabe na mochila. Ficou no chão.' : K.sim, 2.2);
}
function catou(c) {
  const corpo = eu.corpo; c.vazioDia = G.dia;
  const n = 1 + (R() < 0.5 ? 1 : 0) + (R() < 0.3 ? 1 : 0) + (c.boa ? 2 : 0), sobra = BAS.PROD.recebe('sucata', n); BAS.PROD.ajuda('sucata', c.x, c.y); if (sobra) largaChao('sucata', sobra);
  const extra = [];
  if (c.boa && R() < 0.35 && guarda(corpo.grade, 'oleo') === 0) extra.push('uma lata de óleo ainda lacrada');   // v49: as naves têm peça boa
  if (G.q.eng === 1 && !tem(corpo, 'engrenagem') && (R() < 0.4 || ++G.tentEng >= 3)) { guarda(corpo.grade, 'engrenagem'); extra.push('uma engrenagem inteira'); }
  else if (R() < 0.15) { guarda(corpo.grade, 'trapos'); extra.push('uns trapos'); }
  else if (R() < 0.12) { guarda(corpo.grade, 'flecha', 3); extra.push('umas flechas tortas'); }
  else if (R() < 0.08) { guarda(corpo.grade, 'tamaras'); extra.push('um saquinho de tâmaras'); }
  else if (R() < 0.05) { if (guarda(corpo.grade, 'ferroArca') === 0) extra.push('um lingote com o selo da Arca (contrabando)'); }
  else if (R() < 0.05) { const it = sorteia('faca', 2); if (guardaIt(corpo.grade, it) === 0) extra.push('uma ' + nomeIt(it).toLowerCase() + ' enterrada'); }
  som.achou();
  aviso('No meio da ferrugem: ' + (n > 2 ? 'um bom punhado de sucata' : n > 1 ? 'dois pedaços de sucata' : 'um pedaço de sucata') + (extra.length ? ' e ' + extra.join(' e ') : '') + '.');
  for (let i = 0; i < 10; i++) G.brilhos.push({ x: c.x + entre(-30, 30), y: c.y - entre(20, 60), t: 0, v: entre(0.4, 0.8) });
}

// ---------- conversas com escolhas e tarefas ----------
const PROSA = {
  ...PROSA_VIDAS, ...PROSA_POVO, ...PROSA_VILA, ...PROSA_CINZAS, ...PROSA_ARCA, ...PROSA_VERDE, ...PROSA_DUNAS, ...PROSA_SALNORTE,
  odete: [
    ['A Guilda leva sal pro norte e traz sucata pro sul. Paga bem, mas cobra caro de quem perde carga.'],
    ['A Corcunda aguenta peso que é uma beleza. Lenta, mas não para. A Garapa é lagarto: ligeira, e passa dois dias sem água.'],
    ['No Cemitério de Naves, os Cascos selvagens dormem nos porões. Batem forte, mas são lentos. Dizem que deixam peça boa.', 'Óleo, chapa, braço inteiro. Os Cascos que andam com a gente compram tudo.'],
    ['Se um bandido te derrubar, ele revira o bicho também. Leva o que tiver mais valor. Bicho de carga é baú com perna.'],
  ],
  ravi: [['Servi na Ferrugem dois anos. Pagavam em ferro. Ferro não se bebe.', 'Agora cobro em cunha, e escolho a briga.'], ['Lança é paciência. Quem tem pressa morre com a ponta da minha na barriga.']],
  brita: [['Escudo eu não tenho. Tenho braço. O braço aguenta.', 'Já levei porrete do Brasa no antebraço. Ele que ficou com a mão doendo.'], ['Quem me contrata não precisa ser bom de briga. Só precisa ficar atrás de mim.']],
  pequi: [['Os Filhos do Sal enxergam longe. O sol não cega a gente como cega vocês.'], ['Flecha minha eu mesmo faço. Pena de calango, ponta de sucata.', 'Não gasto as suas, não se preocupe.']],
  cobrador: [['A Arca guarda a água limpa. Alguém tem que pagar os canos.'], ['Eu só anoto. Quem decide é o Almirante.', 'E o Almirante nunca esquece um nome.']],
  lua: [['Os bandidos das dunas não são todos iguais. O bando do Brasa rouba para comer. As Correntes vendem gente.', 'Com o primeiro eu faço negócio. Com o segundo, nunca.'], ['O que some no Ponto Final às vezes aparece na minha mesa.', 'Eu não pergunto. Você também não.']],
  zuleica: [
    ['O rádio aí no painel? Eu já tirei a pilha. Ele não notou.', 'De dia eu falo mais alto que ele. De madrugada eu tapo a cabeça.'],
    ['Os bandidos do leste não são más pessoas. São pessoas com fome. Dá no mesmo, quando te pegam.'],
    ['Esse ônibus andava, sabia? Meu pai dirigia. Hoje anda só o vento por dentro.'],
  ],
  celeste: [
    ['A água daqui vem de fundo, de muito fundo. Tem gosto de ferro e de antigamente.'],
    ['Aquela ossada no sul era de um bicho que andava no céu. Meu avô jurava.', 'Eu acredito em metade.'],
    ['À noite, fica na luz dos lampiões. No escuro, o deserto tem dono.'],
    ['Aquela ossada era de um bicho do tempo de antes. Dizem que ainda tem veneno nos dentes.', 'Eu não encosto.'],
    ['Um caçador saiu da ossada com uma lança feita de um dente do bicho. Foi atrás de uma Couraça e não voltou.', 'Dizem que a lança ficou cravada nas placas do bicho. Ela anda por aí com ela nas costas.'],
  ],
  joca: [
    ['Na fila a gente é um número de passos. Quarenta e dois por carga. Eu ainda conto sem querer.'],
    ['O Brasa não é burro. Ele põe os mais fracos na frente e fica olhando quem cansa primeiro.', 'E não sai de perto da fogueira dele à toa. Lá fora ele é só mais um.'],
    ['O chifre foi na Raspagem. Tentei passar por uma grade. O chifre ficou, e eu também.'],
    ['Minha mãe dizia que tem uma vila dentro do sal, numa fenda, onde ninguém é de ninguém.', 'As Correntes procuram faz tempo. Se um dia você achar, não conta nem para mim.'],
    ['O olho? Um capataz queria saber se escama sente dor.', 'Sente.'],
    ['Gente de sangue quente dorme em qualquer canto. Eu preciso de fogo ou de lã. Deitado no frio, acordo na metade do dia.'],
  ],
  joca2: [
    ['A caravana levava sal da salina até a Ferrugem. Sal compra água, água compra tudo.', 'Menos carregador, pelo visto.'],
    ['O Cascalho não é ruim de conversa. Se você é conhecido no meio deles, ele senta e negocia. O problema é o que ele negocia.'],
    ['Já dormi do lado da ossada. Os ossos rangem com o vento a noite toda. Não preguei o olho.'],
    ['Cobre a Ferrugem paga bem. Mas o cobre bom fica perto da ossada. Tudo de bom fica perto de alguma coisa ruim.'],
    ['Peso se leva com a perna, não com as costas. E com assobio, se der.'],
    ['Na jaula eu contava as rodas que passavam na estrada. Dá para saber a carga pelo rangido.', 'Sal chora. Ferro reclama. Gente não faz barulho nenhum.'],
  ],
  armeiro: [
    ['Ferro bom não se acha, se faz. Esse aqui veio de um trem inteiro que eu desmontei sozinho.'],
    ['Quem bloqueia na hora certa desequilibra o outro. Aí é só entrar com o ferro.', 'Mas se errar a hora, a guarda quebra igual vidro.'],
    ['Peitoral de chapas pesa e esquenta. Mas ninguém morre de calor tão rápido quanto morre de facada.'],
    ['Às vezes chega aqui uma peça melhor: lâmina que gela, ponta que envenena. Fica no canto da armaria, mais cara.', 'Borda verde é boa, azul é rara. Dourada... dourada eu nunca vendi.'],
    ['Quem não te vê não se defende. Chega agachado por trás e o primeiro golpe entra inteiro.'],
  ],
};
// ---------- conversas do Ponto Final ----------
const DICA = { ...DICA_VIDAS, ...DICA_VILA, zaira: 'a Velha Zaíra', sadi: 'o Sadi', mirra: 'a Mirra', uba: 'o Ubá', tome: 'o Tomé', nur: 'a criança', seiva: 'a Dona Seiva', cipo: 'o Cipó', tari: 'a Tari', broto: 'o Broto', remanso: 'o Seu Remanso', zelador: 'o Porteiro', perolino: 'o Perolino', alva: 'a Doutora Alva', jacinta: 'a Jacinta', leocadia: 'a senhora de branco', celso: 'o senhor de branco', cota: 'a Cota', lata: 'a Lata', chapa: 'o Seu Chapa', tampa: 'a criança', marola: 'a Marola', quilha: 'o Quilha', quiteria: 'a Quitéria', tenaz: 'o Mestre Tenaz', nilza: 'a Nilza', fuligem: 'a criança', parafuso: 'o Parafuso', devedor: 'quem está na corrente', comboio: 'o carregador', jandira: 'a Jandira', tibo: 'o Mestre Tibo', irani: 'a Irani', abade: 'o Abade Severo', novica: 'a Noviça Lúmen', zinco: 'o Zinco', odete: 'a Odete da Guilda', ravi: 'o Ravi', brita: 'a Brita', pequi: 'o Pequi', cobrador: 'o Cobrador do Dízimo', lua: 'a Lua', joana: 'a Velha Joana', tobias: 'o Tobias', sesh: 'o Sesh', varo: 'o Varo', passante: 'o morador', kesh: 'o Kesh', ishka: 'a Ishka', tonha: 'a Tonha', anselmo: 'o Velho Anselmo', vela: 'a Irmã Vela', dimas: 'o Dimas', mirela: 'a Mirela', bento: 'o Ferreiro Bento', lauro: 'o Seu Lauro', iris: 'a Dona Íris', guardaPF: 'o guarda' };
Object.assign(DICA, { tesh: 'o Tesh', osha: 'a Osha', rukh: 'o Rukh', sira: 'a Sira', nila: 'a moradora', oru: 'o morador', caravana: 'o mestre da caravana', caravaneiro: 'o caravaneiro', mascate: 'o mascate', peregrino: 'o peregrino' });
Object.assign(PROSA, {
  tonha: [
    ['Isso aqui se chama Ponto Final porque era o fim da linha do trem. O trem acabou. O nome ficou.'],
    ['A Última Gota é o bar mais velho do sal. Meu pai abriu com um barril e um balcão de porta de vagão.', 'O balcão é o mesmo até hoje. O barril, não pergunte.'],
    ['Aqui dentro ninguém briga. Quem quer sangue vai lá para as dunas. Quem quer cerveja fica.'],
    ['Escuta mais do que fala, andarilho. Bar é onde o deserto conta os segredos dele.'],
  ],
  anselmo: [
    ['Tá vendo aquela coisa enorme no horizonte, de dia? A Arca. Naves empilhadas, uma em cima da outra, mais alto que montanha.', 'Lá dentro tem água limpa saindo da parede. Eu vi. Uma vez só.'],
    ['Embaixo da Arca fica a gente de baixo. Favela de zinco subindo pelas naves feito trepadeira.', 'Lá em cima, médico de verdade. Lá embaixo, gente igual a nós.'],
    ['Pra entrar na Arca precisa de passe. Comprado, ganho ou falsificado. Eu tentei os três.', 'Por isso eu tô aqui, tomando cerveja de cacto.'],
    ['Essas cunhas no seu bolso? Cobre batido na Arca, com furo no meio pra enfiar no cordão.', 'A Arca cunha, o deserto inteiro aceita. Engraçado, né? Quem nunca entrou lá usa o dinheiro de lá.'],
    ['Antes do sal, isso aqui era mar. Ninguém acredita. Mas cava fundo que você acha concha.'],
  ],
  vela: [
    ['A Torre chama. De noite, olha para o leste e você vê o fogo lá no alto, no meio da tempestade de sal.'],
    ['Os rádios velhos falam sozinhos, sabia? A voz diz nomes. Às vezes, o nome de quem está ouvindo.', 'Se o seu disser o seu, venha falar comigo.'],
    ['Ninguém que foi até a Torre voltou. Nós dizemos que é porque lá é melhor.', 'Os outros dizem outra coisa.'],
    ['A tempestade de sal em volta da Torre nunca para. Nem de dia, nem de noite. Nem por cem anos.'],
  ],
  dimas: [
    ['Eu usava a marca da Ferrugem no braço. Queimei com ferro quente para tirar. Ficou pior.'],
    ['O Senhor da Ferrugem não quer as vilas. Quer o que tem embaixo delas: ferro, cobre, trilho velho.', 'Onde ele passa, sobra posto e cinza.'],
    ['Aquele posto avançado no norte é só o dedo mindinho da Ferrugem. A mão inteira vem atrás.'],
    ['Se um guarda da Ferrugem perguntar de mim, você nunca me viu. Combinado? Combinado.'],
  ],
  mirela: [
    ['Caravana de sal sai da salina, passa pelo Posto 7 e chega aqui. Quando chega.'],
    ['Calango bom de caçar fica nas dunas entre o Poço e o Posto. Assado com sal, vale mais que pão.'],
    ['Já atravessei o deserto de ponta a ponta. A leste daqui é só areia, pedra e coisa que morde.', 'Ainda.'],
    ['Quer ganhar cunha honesta? Leva sal da salina para quem paga. Sal compra água, água compra tudo.'],
  ],
  bento: [
    ['Forja de cidade é diferente da Ferrugem: aqui o ferro é bom e o preço é justo. Quase justo.'],
    ['Maça pesada derruba, mas cansa. Espada é o meio do caminho. Faca é para quem é rápido ou covarde.'],
    ['Às vezes entra aqui uma lâmina com borda colorida. Verde é boa, azul é rara. Dourada eu só vi uma vez, na mão de um morto.'],
  ],
  lauro: [
    ['Fogueira se monta assim: três lenhas e uma pederneira. Abre a mochila, usa a pederneira, e pronto: fogo onde você estiver.', 'Na brasa, carne crua vira janta.'],
    ['Picareta, corda, lenha, lampião. Coisa que não briga, mas que deixa você vivo.'],
    ['Um dia vou vender parede, telhado, porta. Gente quer ter um canto. O deserto é grande demais para dormir no chão.'],
  ],
  iris: [
    ['Roupa boa no deserto é a que deixa o sol escorregar. Pano claro e largo. Preto só para quem quer morrer bonito.'],
    ['Esse bordado vermelho é fio de sal tingido. Leva uma semana para fazer uma manga.'],
    ['A brigantina parece casaco, mas tem placa por dentro. Quem te vê na rua não sabe que você vai para a briga.'],
  ],
  kesh: [
    ['Vocês chamam a gente de Escamados. A gente se chama de Filhos do Sal. Estávamos aqui quando isso tudo era fundo de mar.'],
    ['Sangue frio, dizem. É verdade: de dia eu ando o deserto inteiro sem beber. De noite, mal levanto o braço.'],
    ['Meu povo vive nas fendas da salina grande, muito a leste. Lá embaixo é fresco e escuro, e a água canta.'],
    ['Os humanos da Arca chamavam a gente de bicho. Hoje pagam caro por um guia escamado para atravessar o sal.', 'O mundo dá voltas. Igual cauda.'],
  ],
  ishka: [
    ['Eu e a Mirela atravessamos o deserto juntas. Ela carrega a conversa, eu carrego a água.'],
    ['Escama troca uma vez por ano. Dói. Não pergunte.'],
    ['A Torre? Meu avô dizia que ela já existia quando o mar secou. Que foi ela que bebeu o mar.'],
  ],
  passante: [
    ['Bom dia. Ou boa tarde. Com esse sol, tudo é meio-dia.'], ['O bar da Tonha é ali na praça. Fala que eu mandei.'],
    ['Cuidado na estrada de noite. As hienas.'], ['Não tenho nada pra vender, não. Vai nas barracas.'],
    ['Tá vendo a caixa d\'água? Meu avô subiu nela pra ver a Arca. Disse que viu.'], ['Hoje tem vento. Amanhã tem areia em tudo.'],
  ],
  guardaPF: [
    ['No Ponto Final, arma fica na bainha. Puxou, saiu da cidade.'],
    ['Os bandidos não vêm até aqui. Ainda. A gente fica de olho na estrada do noroeste.'],
    ['Viu o quadro aí do lado? Procurado de verdade, não papel velho. Traz a prova que a gente confere.'],
  ],
  joana: [
    ['Essa estaçãozinha era a penúltima parada. Os passageiros desciam, bebiam do poço e seguiam até o Ponto Final.', 'Hoje desce só poeira.'],
    ['O trilho ainda zune quando venta forte. Meu marido dizia que é o trem voltando. Ele morreu esperando.'],
    ['Aqui ninguém paga Dízimo. O Cobrador vem até o portal do Ponto Final e volta. Diz que a vila é pobre demais para valer a viagem.', 'Graças a Deus pela pobreza.'],
    ['No oásis tem água boa e tâmara de graça. E hiena. A água é de todo mundo, inclusive delas.'],
  ],
  tobias: [
    ['Eu cuidava da linha. Apertava parafuso, tirava areia do trilho. A linha acabou e eu continuei acordando cedo.'],
    ['A Estação Velha é o fim dos trilhos. Embaixo dela tem túnel do Reino, de quando o trem ia mais longe.', 'Hoje as Correntes moram lá. Gente que vende gente.'],
    ['O último trem levava o cofre do Reino. Ninguém sabe o que tinha dentro. Todo mundo sabe o que diz que tinha.'],
  ],
  sesh: [
    ['A Joana deixou a gente dormir no galpão. Humano bom existe. Pouco, mas existe.'],
    ['Lá embaixo, o Capataz contava a gente de manhã e de noite. Se faltasse um, ele batia em dois.'],
    ['Sangue frio, a gente aguenta o sol. A noite nos túneis quase matou o Varo.'],
  ],
  varo: [
    ['Obrigado. Não sei falar mais que isso. Obrigado.'],
    ['Os Filhos do Sal vivem nas fendas da salina. Se for lá, diga que o Varo está vivo.'],
  ],
});
const CONVERSA_BAR = {
  ravi: ['Alguém precisa de lança?', 'Três dias, preço justo.'], brita: ['Quem bate primeiro bate duas vezes.', 'Hmpf.'], pequi: ['Sssó de longe.', 'O vento hoje puxa pra esquerda.'], lua: ['Psiu.', 'Fala baixo.'],
  tonha: ['Mais uma?', 'Quem quebrar copo paga dois.', 'A sopa tá no fogo.'],
  anselmo: ['No meu tempo, a água era de graça.', 'A Arca brilhou de novo ontem.', 'Hmpf.'],
  vela: ['A Torre está chamando mais alto.', 'Ouviram o rádio essa noite?', 'Que o sal nos poupe.'],
  kesh: ['Sssim. Mais uma.', 'Noite fria hoje.', 'O sal lembra de tudo.'],
  ishka: ['Mirela, conta a do camelo.', 'Ninguém aqui sabe assar calango direito.', 'A estrada tá quieta demais.'],
  dimas: ['Fecha essa porta, tem vento.', 'Ninguém viu ninguém.', 'Mais uma, Tonha.'],
  mirela: ['As hienas riram a noite toda na estrada.', 'A caravana sai quando o vento parar.', 'Trinta dias de areia. Trinta!', 'Alguém viu meu camelo?'],
};
const BOATOS = [
  () => procAtual() ? ['Dizem que o ' + procAtual().nome + ' ' + procAtual().onde + '.', 'A Ferrugem paga bem pela cabeça dele. Inteira, de preferência presa a ele.'] : ['Os procurados sumiram das estradas. Alguém andou trabalhando direito.'],
  () => ['Contam de uma lança feita de dente da ossada, ainda envenenada, cravada nas placas de uma Couraça. Quem derrubar o bicho fica com ela.'],
  () => ['O cobre bom fica no sul, nas pedras perto da ossada, e no canto nordeste, depois da pedreira. Pesa, mas a Ferrugem paga.'],
  () => G.donos.brasaCaiu ? ['Ouvi dizer que o Brasa caiu. Foi você? Não precisa responder. O bar inteiro já sabe.'] : ['O Brasa, chefe dos bandidos do leste, tem uma maça que pega fogo. Quem chega perto quando ele ruge não conta a história.'],
  () => ['Os bandidos dormem na madrugada, em volta da fogueira. Quase todos. Sempre tem um que fica acordado.'],
  () => ['De noite, a estrada velha até o Posto 7 é das hienas-do-sal. Andam em três e riem antes de morder.', 'De dia elas dormem. Viaja com sol, andarilho.'],
  () => ['Ao sul daqui mora uma Couraça. Bicho do tamanho de uma casa, com placas na frente e chifre no focinho.', 'Por trás ela é mole. Mas quem chega por trás de uma Couraça?'],
  () => ['Tem um cachorro magro rondando a praça. Ninguém é dono. Quem der comida, ganha um amigo pra vida inteira.'],
  () => ['Tem gente dizendo que viu luz andando de noite lá no leste, longe, onde não tem nada. Luz de lanterna. Ou de outra coisa.'],
  () => G.q.capataz ? ['Dizem que os túneis da Estação Velha ficaram quietos. Alguém apagou o Capataz das Correntes.'] : ['As Correntes fizeram toca debaixo da Estação Velha, no fim dos trilhos. O Capataz deles vende gente para as minas de sal.'],
  () => ['Sal, no Ponto Final, vale o dobro do que vale lá no leste. E lenha, lá, vale mais que sal. Faz a conta.'],
  () => ['Depois da Estação Velha o chão fica branco, até onde a vista vai. Quem vai sem chapéu volta sem enxergar.', 'Tem gente que mora lá. Dentro do chão.'],
  () => ['Pregaram um quadro de procurados do lado de dentro do portal. Paga bem, e não precisa trazer vivo.'],
  () => ['Seguindo a estrada para o leste tem a Vila do Trilho. Gente pobre e boa. E ao sul dela, um oásis de verdade, com água que dá para ver.'],
];
function boato() {
  if (G.conversa.boatoR !== G.dia && R() < 0.4) { const b = RIV.boato(); if (b) { G.conversa.boatoR = G.dia; return b; } }   // quem anda contando que te derrubou
  if (G.conversa.boatoC !== G.dia && R() < 0.35) { const b = CAT.boato(); if (b) { G.conversa.boatoC = G.dia; return b; } }   // quem sumiu, quem foi vendido
  if (G.conversa.boatoK !== G.dia && R() < 0.4) { const b = COMC.boato(); if (b) { G.conversa.boatoK = G.dia; return [b]; } }   // o que se fala da sua caravana
  if (G.conversa.boatoS !== G.dia && R() < 0.4) { const b = SOLO.boato(); if (b) { G.conversa.boatoS = G.dia; return [b]; } }   // os mestres, os bichos grandes e o que está fechado
  if (G.conversa.boatoF !== G.dia && R() < 0.5) { const b = FAC.boato(); if (b) { G.conversa.boatoF = G.dia; return b; } }   // quem tomou o quê
  if (G.conversa.boatoE !== G.dia && R() < 0.5) { G.conversa.boatoE = G.dia; return EST.boatoEstrada(); }   // v54: o que se fala das estradas
  if (G.conversa.boatoD !== G.dia || R() < 0.25) { const b = R() < 0.14 && VAZ.boato() || R() < 0.12 && DUN.boato() || R() < 0.1 && NOR.boato() || R() < 0.2 && VER.boato() || R() < 0.18 && VID.boato() || R() < 0.25 && ARC.boato() || R() < 0.3 && CIN.boato() || R() < 0.35 && EMB.boato() || DON.boato(); if (b) { G.conversa.boatoD = G.dia; return b; } }   // v55: quem manda onde
  const i = (G.conversa.boato || 0) % BOATOS.length; G.conversa.boato = i + 1;
  return BOATOS[i]();
}
function falaCidadao(c) {
  const corpo = eu.corpo, id = c.id, tchau = { txt: 'Até mais', f: () => {} };
  if (id === 'guardaPF') return G.fama('moradores') < -0.5 ? abreFala(c.nome, ['Tô de olho em você. Uma confusão e você dorme lá fora.']) : prosa('guardaPF', c.nome);
  if (c.mercenario && !c.regiao) return falaMerc(c);
  if (c.cena) return CEN.fala(c);
  if (c.barbeiro) return PES.barbeiro(c.nome);
  if (MEMB.GENTE[c.id]) return MEMB.fala(c);   // os de braço ou perna mecânica
  if (c.daCar !== undefined) return COMC.fala(c);
  if (c.id === 'contato') return FAC.fala(c);
  if (c.solo) return SOLO.fala(c);
  if (c.estrada !== undefined) return EST.fala(c);
  if (c.viajante) return falaViajante(c);
  if (c.fendas) return falaFendas(c);
  if (c.terra) return DON.fala(c);
  if (c.regiao) return VID.fala(c);
  if (c.vp || c.vpCobra) return VPE.fala(c);
  if (c.povo) return POVO.fala(c);
  if (c.cinzas) return CIN.fala(c);
  if (c.arca) return ARC.fala(c);
  if (c.verde) return VER.fala(c);
  if (c.dunas) return DUN.fala(c);
  if (c.funda) return NOR.fala(c);
  if (c.daBase) return BAS.fala(c);
  if (id === 'cobrador') return falaCobrador(c);
  if (id === 'lua') return falaLua(c);
  if (c.preso) return G.q.capataz >= 2 ? abreJaulas() : abreFala(c.nome, [eu.raca === 'escamado' ? 'Um Filho do Sal solto? Então ainda tem jeito...' : raca().maquina ? 'Um Casco? Você não é das Correntes...' : 'Humano? Você não é das Correntes...', 'O Capataz tem a chave das jaulas no cinto. Ele fica lá embaixo, no pátio, depois da descida.']);
  if (id === 'dimas' && (!G.q.ancora || G.q.ancora === 4 && tem(corpo, 'meiaAncora'))) return falaDimas(c);
  if (id === 'joana') return falaJoana(c);
  if (id === 'odete') return falaGuilda(c);
  if (c.arte === 'benzedeira') return falaBenzedeira(c);
  if (!c.loja) return prosa(id, c.nome);
  if (id === 'tonha') {
    const pri = !G.conversa.tonha;
    abreFala('Tonha', pri ? [eu.raca === 'escamado' ? 'Um Filho do Sal! Entra, entra. Aqui escama e pele pagam o mesmo preço.' : 'Bem-vindo à Última Gota. Cerveja de cacto, sopa quente e boato fresco.', 'O que vai ser?'] : [['Senta aí. O que vai ser?'], ['Voltou! O deserto não te comeu ainda.'], ['Fala, andarilho.']][G.dia % 3], () => escolhas('Tonha', [
      { txt: 'Comer e beber', f: () => abreLoja('tonha') },
      G.q.ancora === 4 && tem(corpo, 'meiaAncora') && { txt: 'Deixar a meia âncora escondida com a Tonha', f: () => {
        tira(corpo.grade, 'meiaAncora', 1); corpo.cunhas += 40; G.q.ancora = 6; som.missao();
        abreFala('Tonha', ['Debaixo do balcão tem um fundo falso que nem o Cobrador acha.', 'Enquanto ela ficar aqui, nem a Ferrugem nem o Império viram rei de ninguém. Toma quarenta cunhas, e hoje você bebe de graça.'], () => { tarefaFeita('A meia âncora'); setTimeout(() => { mudaFama('moradores', 0.3); mudaFama('ferrugem', -0.1); mudaFama('imperio', 0.05); }, 4400); });
      } },
      { txt: 'Ouvir os boatos', f: () => abreFala('Tonha', boato(), () => falaCidadao(c)) },
      DIN.opcaoBoato(() => falaCidadao(c)), BAS.opcaoTonha(() => falaCidadao(c)),
      G.rodada !== G.dia && { txt: 'Pagar uma rodada para o bar (oito cunhas)', off: corpo.cunhas < 8, f: () => {
        corpo.cunhas -= 8; G.rodada = G.dia; som.moeda(); mudaFama('moradores', 0.08);
        for (const n of cidadaos) if (!n.oculto && !n.horario && n.id !== 'tonha' && noBar(n)) balao(n, ['Saúde!', 'Ao andarilho!', 'Essa é das boas.', 'Que o sal te poupe!'][n.x % 4 | 0], 3);
        abreFala('Tonha', ['Uma rodada pela casa do andarilho!', 'Escuta, já que você é gente boa: o Velho Anselmo já entrou na Arca. Uma vez. Pergunta a ele como.']);
      } },
      !(G.casa && G.casa.dono) && { txt: temCasa() ? 'Pagar mais uma semana da casa (' + extenso(CASA_ALUGUEL) + ' cunhas)' : 'Alugar a casa da porta azul (' + extenso(CASA_ALUGUEL) + ' cunhas por semana)', off: corpo.cunhas < CASA_ALUGUEL, f: () => alugaCasa() },
      !(G.casa && G.casa.dono) && { txt: 'Comprar a casa: consertar o telhado', f: () => compraCasa() },
      { txt: 'Dormir num catre nos fundos (cinco cunhas)', off: corpo.cunhas < 5, f: () => {
        if (eu.need.sono < 0.3) { aviso('Você não está com sono.', 2); return; }
        corpo.cunhas -= 5; som.moeda(); { const [x, y, w] = CASA('bar').sala; Object.assign(eu, { sub: true, x: x + w - 120, y: y + 330 }); } dormir(true);
      } },
      { txt: 'Conversar', f: () => prosa('tonha', 'Tonha', () => falaCidadao(c)) },
      tchau,
    ]));
    return;
  }
  const oi = { bento: ['Lâmina, ponta ou pancada? Aqui tem de tudo.'], lauro: ['Seu Lauro, às ordens. Se não tem aqui, não tem no deserto.'], iris: ['Chega mais, deixa eu ver esse trapo que você tá vestindo.', '...É. Tem jeito.'] }[id];
  abreFala(c.nome, id === 'bento' && TEM.repara('bento') || oi, () => escolhas(c.nome, [
    { txt: 'Negociar', f: () => abreLoja(c.loja) },
    id === 'bento' && TEM.opcao('bento', c.nome, () => falaCidadao(c)),
    ...(id === 'bento' ? MEMB.opcoes(c, 'bento', () => falaCidadao(c)) : []),
    id === 'bento' && G.lendas.obra && { txt: G.dia >= G.lendas.obra.dia ? 'Buscar a arma preta' : 'Perguntar da arma preta', f: pegaObra },
    id === 'bento' && !G.lendas.obra && conta(eu.corpo.grade, 'ferroCeu') > 0 && Object.keys(LENDARIAS).some(k => LENDARIAS[k].forja && !G.lendas[k]) && { txt: 'Mostrar o ferro do céu', f: forjaDoCeu },
    id === 'bento' && { txt: 'Pedir para afiar as armas', f: () => bancada('bento') },
    id === 'bento' && SOLO.opEncaixe(c.nome, () => falaCidadao(c)),
    id === 'iris' && { txt: 'Pedir para remendar a roupa', f: () => DIN.remenda(c.nome, () => falaCidadao(c)) },
    ...(id === 'lauro' ? DIN.opcoesLauro(() => falaCidadao(c)) : []),
    id === 'lauro' && MEMB.servico('sucata', c, () => falaCidadao(c)),
    { txt: 'Conversar', f: () => prosa(id, c.nome, () => falaCidadao(c)) },
    tchau,
  ]));
}

// v57: a benzedeira cura na rua, por um preço que depende do estrago
function falaBenzedeira(c) {
  const mal = FER.soma(eu), dele = malDeles(), doentes = NOSSOS.filter(j => j.J.mal() > 0.05), nomesD = doentes.map(j => j.nome).join(' e do '), n = Math.round(6 + 26 * (1 - eu.vida) + 14 * mal + 14 * dele + (eu.sangra > 0.05 ? 5 : 0) + 18 * Object.keys(G.dest.grave).length), voce = eu.vida < 0.9 || mal > 0.1 || eu.sangra > 0.02, ruim = voce || dele > 0.15;
  if (!raca().maquina && !voce && ruim) return abreFala('Benzedeira', ['Você está bem. Já ' + (doentes.length > 1 ? 'esses dois aí...' : 'esse rapaz aí...')], () => escolhas('Benzedeira', [
    { txt: 'Pedir que ela cuide do ' + nomesD + ' (' + extensoF(n) + ' cunhas)', off: eu.corpo.cunhas < n, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= n; som.moeda(); passaTempo(60); dosDois(J => J.cuida()); som.enfaixa(); aviso(doentes.length > 1 ? 'Os dois levantam, mexem os ombros e riem. Inteiros.' : 'O ' + nomesD + ' levanta, mexe o ombro e ri. Inteiro.', 3); } },
    { txt: 'Deixar assim', f: () => {} }]));
  if (raca().maquina) return abreFala('Benzedeira', ['Reza não pega em chapa, filho de ferro. Procura quem tenha solda.']);
  abreFala('Benzedeira', ruim ? ['Senta aqui na soleira. Deixa eu ver isso.', 'Arruda, casca-amarga e pano limpo. A reza é de graça, o resto custa.'] : ['Corpo inteiro, cabeça no lugar. Volta quando um dos dois faltar.'], () => { if (ruim) escolhas('Benzedeira', [
    { txt: 'Deixar ela cuidar (' + extensoF(n) + ' cunhas)', off: eu.corpo.cunhas < n, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= n; som.moeda(); passaTempo(60); eu.vida = 1; eu.sangra = 0; FER.zera(eu); dosDois(J => J.cuida()); DES.cura(); aviso('Uma hora depois, a dor virou só lembrança.', 3); } },
    { txt: 'Aguentar', f: () => {} }]); });
}
// v56: o ferro do céu na mão do Bento. Três armas, uma de cada, e ele leva dois dias em cada uma.
function forjaDoCeu() {
  const corpo = eu.corpo, tenho = conta(corpo.grade, 'ferroCeu'), n = k => ['', 'um pedaço', 'dois pedaços', 'três pedaços'][k];
  abreFala('Ferreiro Bento', ['Ele pega a pedra, quase deixa cair, e não fala nada por um tempo.', 'Isso não saiu de mina nenhuma. Deixa comigo, eu faço uma coisa que você não vai ver duas vezes.'], () => escolhas('Ferreiro Bento', [
    ...Object.entries(LENDARIAS).filter(([k, L]) => L.forja && !G.lendas[k]).map(([k, L]) => ({ txt: (L.base === 'sabre' ? 'Um ' : 'Uma ') + ITENS[L.base].nome.toLowerCase() + ' (' + n(L.forja) + ' e ' + L.cunhas + ' cunhas)', off: tenho < L.forja || corpo.cunhas < L.cunhas, porque: tenho < L.forja ? 'Falta ferro do céu. Ele cai longe daqui, e brilha de noite.' : 'Faltam cunhas.',
      porque: tenho < L.forja ? 'Com esse tanto de ferro não dá.' : 'Faltam cunhas.', f: () => {
        tira(corpo.grade, 'ferroCeu', L.forja); corpo.cunhas -= L.cunhas; som.moeda(); G.lendas.obra = { k, dia: G.dia + 2 };
        abreFala('Ferreiro Bento', ['Me dá dois dias. E não conta para ninguém que isso está aqui.']);
      } })),
    { txt: 'Guardar de volta', f: () => {} },
  ]));
}
function pegaObra() {
  const O = G.lendas.obra;
  if (G.dia < O.dia) { abreFala('Ferreiro Bento', ['Ainda não. Esse ferro não obedece, tem que convencer.']); return; }
  const it = novaLendaria(O.k), nome = LENDARIAS[O.k].nome;
  if (guardaIt(eu.corpo.grade, it) !== 0 && !armaNoCorpo(it)) { abreFala('Ferreiro Bento', ['Está pronta, mas você não tem onde levar. Abre espaço e volta.']); return; }
  G.lendas[O.k] = 1; delete G.lendas.obra; G.flash = 0.35; som.achou();
  abreFala('Ferreiro Bento', ['Pronta. Chamei de ' + nome + '. Leva logo, antes que eu desista de vender.']);
}

// ================= v53: o Sal Branco =================
// A Vila das Fendas não se abre para qualquer um. Quem é Escamado, quem soltou o Sesh e o Varo, ou quem fez alguma coisa por
// eles (deu água, enfrentou os raspadores) é recebido. Nada disso vira tarefa nem aviso: só muda o jeito como falam com você.
// G.fendas = { conf (0 a 1), agua (dia em que você deu água), gole (dia do gole), canta (dia em que a água voltou), soube }
const confiado = () => FAC.e('fendas') || eu.raca === 'escamado' || G.q.escamados === 2 || G.fendas.conf >= 0.6;
function confia(k) { mudaFama('fendas', k); if (k < 0) PRO.fato('fendas', { x: Math.min(1, -k * 8) }); }
function usaCorda(c) {
  som.passo(false, false); $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 120);
  const [x, y] = c.para; Object.assign(eu, { x, y, vx: 0, vy: 0, trava: null });
  amigos().filter(a => !a.sub && a.modo !== 'espera' && a.modo !== 'fica' && dist(a, eu) < 700).forEach((a, i) => Object.assign(a, { x: x - 45 - i * 40, y: y + 8, vx: 0, vy: 0 }));
}
// v58: beber e comer levam um instante, agachado. Dá para fazer no meio da briga, mas apanhar, rolar ou andar interrompe (e nada se gasta)
function gesto(qual, fim, dur = 1.5) {
  if (eu.estado !== 'livre' || eu.caido || G.evento) return false;
  eu.estado = qual; eu.vx = eu.vy = 0; eu.alvoMouse = null; eu.bloqueando = false;
  eu.acao = { t: 0, dur, fim, toca: raca().maquina && qual === 'bebe' ? 'chia' : qual }; return true;
}
function largaGesto() { if (eu.estado === 'bebe' || eu.estado === 'come') { eu.estado = 'livre'; eu.acao = null; } }
function bebe(txt) {
  gesto('bebe', () => {
    eu.need.sede = 0; G.avisou.sede = 0;
    eu.corpo.agua = Math.max(eu.corpo.agua || 0, aguaMax(eu.corpo));
    aviso(raca().maquina ? 'Você joga água na chapa quente. Ela chia e esfria.' : txt, 3);
  });
}
function falaJarro() {
  const corpo = eu.corpo, F = G.fendas, canta = !!F.canta, perto = cidadao('osha');
  abreFala('O jarrão', [canta ? 'Cheio até a boca, escorrendo pelo barro. As crianças molham as mãos e correm.' : 'Um jarro da altura de um homem. No fundo escuro, um palmo de água. A concha está seca.'], () => escolhas('O jarrão', [
    { txt: canta ? 'Beber' : 'Beber um gole', off: !canta && F.gole === G.dia, porque: 'Você já bebeu hoje. O resto é de quem mora aqui.', f: () => {
      if (canta) return bebe('Água fria, com gosto de pedra. Você bebe até cansar.');
      gesto('bebe', () => { F.gole = G.dia; eu.need.sede = Math.max(0, eu.need.sede - 0.3); aviso('Um gole só, morno e salobro. Ninguém falou nada, mas todo mundo viu.', 3.5); });
    } },
    !canta && { txt: 'Despejar a água do seu cantil', off: !(corpo.agua > 0) || F.agua === G.dia, porque: F.agua === G.dia ? 'Hoje você já deu água.' : 'Você não tem água no cantil.', f: () => {
      confia(0.08 + 0.05 * corpo.agua); PRO.fato('jarro'); corpo.agua = 0; F.agua = G.dia; som.bebe();
      aviso('A água some no barro escuro. Em volta, a conversa para um instante e depois continua, mais baixa.', 4);
      if (dist(perto, eu) < 400) balao(perto, 'O sal viu.', 2.6, 0);
    } },
    { txt: 'Deixar quieto', f: () => {} },
  ].filter(Boolean)));
}
function usaNascente() {
  const F = G.fendas;
  if (F.canta) return bebe('Você bebe da nascente. A nota não para: treme na concha da mão, na boca, no osso.');
  if (F.fio === G.dia) { aviso('Só um fio de água na pedra, e um poço que baixou tanto que mostra os degraus antigos.', 3.5); return; }
  F.fio = G.dia; eu.need.sede = Math.max(0, eu.need.sede - 0.3); som.bebe();
  aviso('Um fio de água escorre na pedra. Dá para molhar a boca. Encostando o ouvido no chão, um baque surdo, sempre igual, vindo do noroeste.', 5);
}
function paraBomba(c) {
  const vigia = bandidos.some(b => b.grupo === 'raspagem' && !b.caido && !b.oculto && b.ia === 'luta');
  if (vigia) { som.nao(); aviso('Com eles em cima, não dá tempo de girar o registro.', 2.5); return; }
  c.parada = true; G.fendas.canta = G.dia; confia(0.6); PRO.fato('bomba'); chuta(0, 5);
  som.em(c.x).bomba(1); som.em(c.x).acerto(0.8, false); barulho(c.x, c.y, 900);
  aviso('O registro range e fecha. A roda dá mais três voltas e para. No silêncio, debaixo do sal, alguma coisa volta a correr.', 6);
}
function dormePouso() {
  if (!confiado()) { som.nao(); abreFala('Sira, do pouso', ['Essas camas são de quem é de casa.', 'Lá em cima tem muito chão.']); return; }
  const gratis = eu.raca === 'escamado' || G.fendas.canta;
  if (eu.need.sono < 0.3) { aviso('Você não está com sono.', 2); return; }
  if (!gratis) { if (eu.corpo.cunhas < 2) { som.nao(); aviso('A Sira pede duas cunhas pela cama.', 2.5); return; } eu.corpo.cunhas -= 2; som.moeda(); }
  dormir(true);
}
Object.assign(PROSA, {
  tesh: [
    ['Sal rosa é do raso. Sal cinza é do fundo. Sal branco é de onde o mar morreu por último.', 'Os humanos compram tudo igual. Melhor para mim.'],
    ['Lenha, aqui, vale mais que sal. Olha em volta: você viu alguma árvore?'],
    ['No Ponto Final pagam o dobro. Mas o Ponto Final é longe, e o sal pesa.'],
    ['Quem anda no branco sem óculos vê o mar de volta. Depois não vê mais nada.'],
  ],
  osha: [
    ['Eu tenho cento e quatro trocas de pele. Lembro de quando o branco ainda era lama.'],
    ['O mar não morreu. Foi bebido. Quem bebeu ainda está de pé, lá no leste, com sede.'],
    ['Os humanos cavam para tirar. A gente cava para morar. É a mesma pá.'],
    ['Quando um dos nossos vai embora, a gente deixa um punhado de sal na porta. Quando volta, varre.'],
  ],
  rukh: [
    ['Siga os panos vermelhos. Se não vir o próximo, não ande. Senta e espera o sol baixar.'],
    ['Eu não uso mapa. O sal tem cheiro: doce onde é grosso, azedo onde é fino. No fino, você cai.'],
    ['Ali para o noroeste as Correntes raspam o chão. Levam o sal que ninguém plantou.', 'Eu desvio. Quem vai comigo desvia também.'],
    ['As hienas daqui são mais claras. E mais magras. Você vai ouvir antes de ver.'],
  ],
  sira: [
    ['Cama de sal é dura na primeira noite. Na segunda, você não quer outra.'],
    ['Aqui embaixo a noite chega depois. O frio também.'],
  ],
  nila: [['Você anda fazendo barulho. Gente de cima sempre anda assim.'], ['Minha irmã foi trabalhar no Ponto Final. Diz que lá chove uma vez por ano. Eu não acredito.'], ['A corda aguenta. Se você não olhar para baixo.']],
  oru: [['Hoje o branco está mansinho. Amanhã ninguém sabe.'], ['Meu avô pescava aqui. Aqui mesmo, onde você está.'], ['Já viu o sal de noite, com as duas luas? Parece que o mar voltou.']],
});
const FRIO_FENDAS = {   // como falam com quem ainda é estranho
  tesh: ['Está vendo as prateleiras? Então viu tudo o que ia ver.', 'Não vendo para quem não conheço.'],
  osha: ['Outro de cima. Bebe pouco e pisa leve.'],
  sira: ['Isto não é pousada de estrada.'],
  nila: ['...'], oru: ['A saída é por onde você entrou.'],
};
const AGUA_FENDAS = {   // o que dizem da água, antes e depois
  cala: { osha: ['A água da gruta cantava. Dava para dormir com ela. Faz duas luas que só pinga.', 'O chão bate, para o lado do noroeste. Dia e noite, igual. Coração de ferro.'], nila: ['Sonhei com a água cantando. Acordei e era o vento.'], oru: ['Antes a gente enchia o jarrão numa manhã. Agora leva a semana.'], sira: ['Meus hóspedes dormiam com a água. Agora dormem com o silêncio. Dormem mal.'] },
  canta: { osha: ['Escuta.', '...', 'Eu achei que ia trocar a última pele sem ouvir isso de novo.'], nila: ['Você ouviu? As crianças não querem mais sair da gruta.'], oru: ['O jarrão transbordou. Transbordou! Minha mãe chorou de raiva do desperdício.'], sira: ['Dorme quando quiser. Hoje a casa canta.'] },
};
function falaFendas(c) {
  const id = c.id, F = G.fendas, corpo = eu.corpo, amigo = confiado(), n = G.conversa[id] || 0;
  const volta = () => falaFendas(c), tchau = { txt: 'Até mais', f: () => {} };
  if (id === 'rukh') {   // o guia trabalha para qualquer um
    abreFala(c.nome, n ? [['Vai atravessar? O sal está firme hoje.'], ['De novo no branco. Você gosta, ou é teimoso.']][G.dia % 2] : [eu.raca === 'escamado' ? 'Parente de longe. Dá para ver pelo passo. Eu sou o Rukh.' : 'Chegou andando? Pelos panos? Então não é bobo. Rukh. Eu levo gente pelo sal.'], () => { G.conversa.rukh = n + 1; escolhas(c.nome, [
      { txt: 'Atravessar com ele até a Estação Velha (' + (FAC.e('fendas') ? 'de graça' : 'dez cunhas') + ')', off: !FAC.e('fendas') && corpo.cunhas < 10, porque: 'Faltam cunhas.', f: () => { if (!FAC.e('fendas')) { corpo.cunhas -= 10; som.moeda(); } comecaEvento('travessia'); } },
      !F.mapa && { txt: 'Pedir que risque o branco no seu mapa (seis cunhas)', off: corpo.cunhas < 6, porque: 'Faltam cunhas.', f: () => {
        corpo.cunhas -= 6; F.mapa = 1; som.moeda();
        for (let y = BRANCO.y - BRANCO.ry; y <= BRANCO.y + BRANCO.ry; y += 350) for (let x = BRANCO.x - BRANCO.rx; x <= BRANCO.x + BRANCO.rx; x += 350) if (noBranco(x, y, 0.95)) descobre(G.visto, x, y, 330);
        abreFala(c.nome, ['Aqui é firme. Aqui é fino. Aqui, não vá.', 'Pronto. Agora você se perde sabendo onde.']); } },
      { txt: 'Conversar', f: () => prosa('rukh', c.nome, volta) }, tchau].filter(Boolean)); });
    return;
  }
  if (!amigo) { G.conversa[id] = n + 1; return abreFala(c.nome, n % 3 === 2 && AGUA_FENDAS.cala[id] && !F.canta ? AGUA_FENDAS.cala[id] : FRIO_FENDAS[id]); }
  // o que mudou desde a última vez que você falou com essa pessoa
  const soube = F.soube || (F.soube = {}), estado = F.canta ? 'canta' : 'amigo';
  let lin = null;
  if (soube[id] !== estado) {
    soube[id] = estado;
    lin = F.canta && AGUA_FENDAS.canta[id] ? AGUA_FENDAS.canta[id] : eu.raca === 'escamado' ? { osha: ['Escama do sul. Vem cá, deixa eu ver. É. Você é dos nossos, só não sabia o caminho.'], tesh: ['Filho do Sal! Entra. Para você eu mostro o bom.'], sira: ['Tem cama. Para parente não se cobra.'] }[id]
      : G.q.escamados === 2 ? { osha: ['O Varo mandou um punhado de sal pela caravana. Junto, o seu nome.', 'Quem abre jaula entra pela porta da frente.'], tesh: ['Você é quem tirou os meninos do túnel. Senta. Compra o que quiser.'], sira: ['A cama do canto é sua, quando vier.'] }[id]
      : { osha: ['Andei perguntando de você. O sal responde devagar, mas responde.', 'Pode ficar.'], tesh: ['A Osha disse que você pode comprar. Então compra.'], sira: ['A Osha falou. Tem cama.'] }[id];
  }
  if (id === 'osha') { const l = FAC.opcoes('fendas', volta); if (l.length) return abreFala(c.nome, lin || [['Senta. O chão é fresco.'], ['Você anda fazendo menos barulho.'], ['Escuta comigo um pouco.']][G.dia % 3], () => escolhas(c.nome, [...l, { txt: 'Conversar', f: () => prosa(id, c.nome, volta) }, tchau])); }
  if (id === 'tesh') { G.conversa.tesh = n; return abreFala(c.nome, lin || [['Rosa, cinza ou branco?'], ['Trouxe lenha? Diz que trouxe lenha.']][G.dia % 2], () => escolhas(c.nome, [{ txt: 'Negociar', f: () => abreLoja('fendas') }, { txt: 'Conversar', f: () => prosa('tesh', c.nome, volta) }, tchau])); }
  if (lin) return abreFala(c.nome, lin);
  if (!F.canta && AGUA_FENDAS.cala[id] && n % 3 === 0) { G.conversa[id] = n + 1; return abreFala(c.nome, AGUA_FENDAS.cala[id]); }
  prosa(id, c.nome);
}
const BALAO_FENDAS = { cala: ['O jarrão está baixo.', 'Fala baixo. Deixa eu escutar.', 'Nada ainda.', 'O chão bateu a noite toda.'], canta: ['Escuta!', 'Está cantando mais alto hoje.', 'Enche até a boca!'], sempre: ['Sssol forte lá em cima.', 'Segura a corda direito.', 'Quem varreu a porta?'] };
function passoFendas(dt) {
  const F = G.fendas, B = M.bomba, dB = dist(eu, B);
  if (!B.parada && !eu.sub && dB < 1500 && (B.bate = (B.bate || 0) - dt) < 0) { B.bate = 1.3; som.em(B.x).bomba(clamp(1 - dB / 1500, 0, 1) ** 1.5); if (naTela(B)) for (let i = 0; i < 3; i++) G.poeira.push({ x: B.x - 24 + entre(-4, 4), y: B.y - 168, vx: entre(-8, 14), vy: entre(-40, -20), t: 0, v: entre(0.8, 1.4), tam: 3, c: [150, 140, 134] }); }
  const casa = eu.sub && casaEm(eu.x, eu.y), naVila = !eu.sub && naFenda(eu.x, eu.y, 80);
  somAgua(G.t, casa && casa.id === 'gruta' ? 1 : casa && casa.id === 'pouso' ? (F.canta ? 0.45 : 0.15) : naVila ? (F.canta ? 0.4 * clamp(1.2 - Math.abs(eu.x - 37180) / 2600, 0.2, 1) : 0.08) : 0, !!F.canta);
  if (Math.hypot(eu.x - LUGAR.fendas.x, eu.y - LUGAR.fendas.y) > 2600) return;
  const noiteF = hora() >= 22 || hora() < 5;
  for (const n of cidadaos) if (n.fendas && n.rotina) {
    if (n.oculto !== noiteF) { n.oculto = noiteF; if (noiteF && G.fala && G.fala.quem === n.nome) fechaFala(); }
    if (n.oculto) continue;
    const [tx, ty] = n.rotina[n.prox], dx = tx - n.x, dy = ty - n.y, d = Math.hypot(dx, dy);
    if (G.fala && G.fala.quem === n.nome || dist(n, eu) < 110) anda(n, 0, 0, dt);
    else if (d > 8) anda(n, dx / d * 46, dy / d * 46 * 0.78, dt);
    else { anda(n, 0, 0, dt); n.espera -= dt; if (n.espera <= 0) { n.prox = (n.prox + 1) % n.rotina.length; n.espera = 8 + R() * 18; } }
    move(n, dt);
  }
  if (naVila && !G.fala && (G.papoF = (G.papoF ?? 5) - dt) < 0) {
    G.papoF = 9 + R() * 8;
    const q = cidadaos.filter(n => n.fendas && !n.oculto && !n.sub && naTela(n)), n = q[R() * q.length | 0], l = R() < 0.5 ? BALAO_FENDAS.sempre : BALAO_FENDAS[F.canta ? 'canta' : 'cala'];
    if (n) balao(n, l[R() * l.length | 0], 3, 0);
  }
}

// ---------- v42: a meia âncora, os túneis das Correntes e o Quadro do Ponto Final ----------
// ---------- v43: facções e contratados ----------
function precoMerc(c) { return Math.round(c.preco * (1 - 0.2 * G.fama('moradores'))); }
function falaMerc(c) {
  const corpo = eu.corpo, M0 = MERCS.find(m => m.id === c.id), outro = merc();
  if (c.contratado) {
    const dias = G.merc.ate - G.dia;
    abreFala(c.nome, [c.vida < 0.5 ? 'Tô de pé. Mais ou menos.' : c.modo === 'segue' ? ['Contrato é contrato. Vai na frente.', 'Tô de olho nas suas costas.'][G.dia % 2] : 'Tô esperando onde você mandou.',
      dias <= 0 ? 'Hoje é o último dia do contrato.' : dias === 1 ? 'Falta um dia de contrato.' : 'Faltam ' + ['', 'um', 'dois', 'três'][dias] + ' dias de contrato.'], () => escolhas(c.nome, [
      c.modo === 'segue' ? { txt: 'Espera aqui', f: () => { c.modo = 'espera'; abreFala(c.nome, ['Tá. Não demora.']); } } : { txt: 'Vem comigo', f: () => { c.modo = 'segue'; abreFala(c.nome, ['Bora.']); } },
      { txt: 'Ordens de combate', info: TATICAS[c.tatica || 'junto'][0], f: () => ordensDe(c) },
      ...subir(c),
      { txt: 'Encerrar o contrato', f: () => { if (eu.levado === c) MEMB.solta(); dispensa(c); abreFala(c.nome, [c.id === 'pedra' ? '(Ele inclina a cabeça, vira e vai.)' : c.id !== 'cida' && M0.lar ? 'Está bem. Daqui eu sei voltar.' : M0.lar ? 'Está bem. Conheço o caminho de volta. Eu amarrei metade dele.' : 'Tá certo. Volto pro bar. Se precisar, sabe onde me achar.']); } },
      { txt: 'Até mais', f: () => {} },
    ]));
    return;
  }
  if (G.vp.entregue && c.id === 'cida') return abreFala(c.nome, ['Eu subo sozinha.']);
  const n = precoMerc(c), dica = M0.desc;
  abreFala(c.nome, [['Procurando braço? ' + dica, 'Três dias por ' + n + ' cunhas. A comida é por minha conta.'], ['Voltou. A oferta tá de pé: três dias, ' + n + ' cunhas.']][G.conversa[c.id] ? 1 : 0], () => {
    G.conversa[c.id] = 1;
    escolhas(c.nome, [
      { txt: outro ? 'Contratar (você já tem ' + (outro.ela ? 'a ' : 'o ') + outro.nome.split(/[ ,]/)[0] + ')' : 'Contratar por três dias (' + n + ' cunhas)', off: !!outro || corpo.cunhas < n, porque: outro ? 'Um contrato por vez. Espere acabar, ou dispense a pessoa.' : 'Faltam cunhas.', f: () => {
        corpo.cunhas -= n; som.moeda(); G.merc = { id: c.id, ate: G.dia + 3 };
        Object.assign(c, { contratado: true, modo: 'segue', tatica: { arco: 'longe', guarda: 'frente' }[c.estilo] || 'junto', caidoT: 0, cd: 1, lado: 1, ladoT: 0, vida: 1, caido: false, estado: 'livre', acao: null, st: {} });
        abreFala(c.nome, ['Fechado. Até o terceiro amanhecer, sua briga é minha briga.'], () => aviso('Ordens rápidas para a equipe: ' + (E.usaPad ? 'segure ' : 'tecla ') + tecla('O', 'Select') + '. Falando com ' + (c.ela ? 'ela' : 'ele') + ', dá para encerrar o contrato.', 4.5));
      } },
      { txt: 'Conversar', f: () => prosa(c.id, c.nome, () => falaMerc(c)) },
      { txt: 'Até mais', f: () => {} },
    ]);
  });
}
// devolve o contratado ao bar (no fim do contrato, ao encerrar, ou no jogo novo)
function dispensa(c, quieto) {
  if (G.merc && G.merc.id === c.id) G.merc = null;
  Object.assign(c, { contratado: false, modo: null, tatica: 'junto', sub: dentroTunel(c.casa.x, c.casa.y), caido: false, vida: 1, estado: 'livre', acao: null, st: {}, alvoLuta: null, bloqueando: false, vx: 0, vy: 0, x: c.casa.x, y: c.casa.y, oculto: false });
  if (!quieto) som.menu();
}
function fimDoContrato() {
  const m = merc();
  if (m && G.dia >= G.merc.ate) { dispensa(m, true); aviso('O contrato ' + (m.ela ? 'da ' : 'do ') + m.nome.split(/[ ,]/)[0] + ' acabou. ' + (m.ela ? 'Ela' : 'Ele') + ' voltou para ' + (MERCS.find(q => q.id === m.id).lar || 'o bar do Ponto Final') + '.', 4.5); }
}
// o contrabando na mochila: o Cobrador do Império revista e toma (quem paga o Dízimo em dia passa sem revista)
const contrabando = () => eu.corpo.grade.l.filter(e => ITENS[e.it.id].ilegal);
function revistaCobrador(c, depois) {
  const l = contrabando();
  if (!l.length || G.fama('imperio') >= 0.45 || G.q.revistaDia === G.dia) return false;
  G.q.revistaDia = G.dia;
  const nomes = [...new Set(l.map(e => nomeIt(e.it).toLowerCase()))].join(', ');
  for (const e of l) eu.corpo.grade.l.splice(eu.corpo.grade.l.indexOf(e), 1);
  som.nao(); mudaFama('imperio', -0.15);
  abreFala(c.nome, ['Parado. Abre a mochila.', 'O que é isso aqui? ' + nomes[0].toUpperCase() + nomes.slice(1) + '. Contrabando, em terra da Arca.', 'Fica tudo comigo. E seu nome vai para o livro preto.'], depois);
  return true;
}
function falaCobrador(c) {
  const corpo = eu.corpo, r = G.fama('imperio');
  if (revistaCobrador(c, () => falaCobrador(c))) return;
  if (raca().maquina && !G.avisou.cobradorCasco) { G.avisou.cobradorCasco = 1; abreFala(c.nome, ['Um Casco. Andando sozinho, sem marca de dono.', 'Pela lei da Arca, tudo que saiu das naves de Sefar é propriedade do Império. Inclusive você.', 'Hoje eu só cobro o Dízimo. Mas o seu nome vai no livro, na página das coisas perdidas.'], () => falaCobrador(c)); return; }
  if (FAC.e('imperio')) return abreFala(c.nome, [G.conversa.cobrF === G.dia ? 'Sim?' : ['Seu nome está em ordem.', 'O livro está quieto hoje. Desconfio.', 'Bom dia. Assine aqui. Não, aqui.'][G.dia % 3]], () => { G.conversa.cobrF = G.dia; escolhas(c.nome, [...FAC.opcoes('imperio', () => falaCobrador(c)), { txt: 'Conversar', f: () => prosa('cobrador', c.nome, () => falaCobrador(c)) }, { txt: 'Até mais', f: () => {} }]); });
  if (G.q.dizimoDia === G.dia) { abreFala(c.nome, [G.q.dizimoPago === G.dia ? 'Já está no livro. Siga em paz, sob a Arca.' : 'Seu nome já está no livro. Na coluna errada.']); return; }
  const taxa = r >= 0.45 ? 0.05 : r < -0.5 ? 0.2 : 0.1, n = Math.max(5, Math.round(corpo.cunhas * taxa));
  const lin = r < -0.5 ? ['Seu nome está no livro preto da Arca.', 'Hoje o Dízimo é dobrado. Para você.'] : r >= 0.45 ? ['Ah, o andarilho que paga em dia. A Arca lembra de quem lembra dela.', 'Para você, meio Dízimo.'] : !G.avisou.cobrador ? ['Em nome da Arca e do Almirante: o Dízimo.', 'Um décimo do que você carrega em cunhas. Quem paga bebe água limpa. Quem não paga, a Arca anota.'] : ['O Dízimo, andarilho.'];
  G.avisou.cobrador = 1; G.conversa.cobrador = G.conversa.cobrador || 0;
  abreFala(c.nome, lin, () => escolhas(c.nome, [
    { txt: 'Pagar o Dízimo (' + n + ' cunhas)', off: corpo.cunhas < n, f: () => {
      corpo.cunhas -= n; som.moeda(); G.q.dizimoDia = G.dia; G.q.dizimoPago = G.dia;
      abreFala(c.nome, ['Anotado. A Arca agradece.'], () => { mudaFama('imperio', 0.15); mudaFama('moradores', -0.03); mudaFama('ferrugem', -0.03); });
    } },
    { txt: 'Não pagar', f: () => {
      G.q.dizimoDia = G.dia;
      abreFala(c.nome, ['Anotado também.', 'A Arca tem memória comprida, andarilho.'], () => { mudaFama('imperio', -0.12); mudaFama('moradores', 0.04); });
    } },
    ...FAC.opcoes('imperio', () => falaCobrador(c)),
    { txt: 'Conversar', f: () => prosa('cobrador', c.nome, () => falaCobrador(c)) },
  ]));
}
function falaLua(c) {
  const corpo = eu.corpo, r = G.rep.bandidos, n = r < -0.5 ? 130 : 60;
  const lin = r < -0.5 ? ['Você derruba gente minha e ainda senta na minha mesa?', 'Coragem. Ou burrice. Quer comprar paz? Vai custar caro.'] : r >= 0.45 ? ['Meu andarilho favorito. Os meninos das dunas falam bem de você.'] : !G.avisou.lua ? ['Psiu. Não aqui no meio. Senta.', 'Os bandidos das dunas não atacam quem paga a proteção. Eu passo o recado. E compro o que você não quer explicar de onde veio.'] : ['Fala baixo. O que vai ser?'];
  G.avisou.lua = 1;
  abreFala(c.nome, lin, () => escolhas(c.nome, [
    { txt: 'Negociar', off: r < -0.5, porque: 'A Lua não negocia com quem caça os amigos dela. Pare de brigar com bandido por uns tempos, ou pague a proteção.', f: () => abreLoja('lua') },
    { txt: 'Pagar a proteção dos bandidos (' + n + ' cunhas)', off: corpo.cunhas < n || r >= 0.75, porque: r >= 0.75 ? 'Os bandidos já respeitam você.' : 'Faltam cunhas.', f: () => {
      corpo.cunhas -= n; som.moeda();
      abreFala(c.nome, ['Recado passado. Por uns tempos, o bando te deixa passar.', 'Mas se você bater num deles, não tem cunha que pague.'], () => { mudaFama('bandidos', Math.max(0.4, 0.2 - G.rep.bandidos)); mudaFama('moradores', -0.05); mudaFama('ferrugem', -0.05); });
    } },
    ...(r < -0.5 && !G.din.divida ? [] : DIN.opcoesLua(() => falaLua(c))), ...FAC.opcoes('bandidos', () => falaLua(c)),
    { txt: 'Conversar', f: () => prosa('lua', c.nome, () => falaLua(c)) },
    { txt: 'Até mais', f: () => {} },
  ].filter(Boolean)));
}
function falaDimas(c) {
  const q = G.q;
  if (!q.ancora) {
    abreFala(c.nome, ['Você tem cara de quem anda longe. Escuta uma coisa que ninguém neste bar quer ouvir.', 'O Senhor da Ferrugem diz que é herdeiro do Reino. Ele tem meio selo real: meia âncora de bronze. Eu vi. Servi na guarda dele.',
      'A outra metade sumiu com o último trem do Reino. Se alguém sabe onde esse trem parou, é a gente da Vila do Trilho. Sai pelo portal e segue a estrada para o leste.'], () => { q.ancora = 1; aprende('selo'); novaTarefa('A meia âncora'); });
    return;
  }
  abreFala(c.nome, ['...Você achou. Deixa eu ver. É ela.', 'Pensa bem antes de entregar. Com as duas metades, o Senhor da Ferrugem diz que é rei e chama os capitães velhos do Almirantado. Pode ser bom para quem passa sede. Pode ser só outro dono.',
    'O Mestre Ruço, no posto da Ferrugem, paga o que você pedir. A Tonha esconde debaixo do balcão, onde nem o Império acha. Ou você fica com ela e espera.']);
}
function falaJoana(c) {
  const q = G.q, corpo = eu.corpo, lin = [];
  if (q.ancora === 1) {
    lin.push('O último trem? Passou aqui faz sessenta anos. Minha mãe viu. Ia para a Estação Velha, no fim dos trilhos, e nunca voltou.', 'O chefe da estação fugiu a pé, com a chave do cofre do trem no bolso. Foi para o oásis do sul. Ninguém viu ele de novo.',
      'E cuidado: as Correntes fizeram toca nos túneis debaixo da estação. Levaram dois Escamados daqui, o Sesh e o Varo. Se puder, traz eles de volta.');
    q.ancora = 2; aprende(['vila', 'estacao']);
    if (!q.escamados) { q.escamados = 1; setTimeout(() => novaTarefa('Os Escamados das Correntes'), 4300); }
  } else if (q.escamados === 2 && !G.avisou.joanaObrigada) { G.avisou.joanaObrigada = 1; lin.push('Você trouxe os meninos. Não tenho como pagar isso.', 'Mas aqui você come e dorme de graça, enquanto eu viver.'); }
  else if (G.avisou.joanaOi) lin.push(['Senta, andarilho. A sopa é rala, mas é quente.', 'Voltou! O trilho zuniu de manhã. Achei que era você.'][G.dia % 2]);
  else { G.avisou.joanaOi = 1; lin.push('Visita na Vila do Trilho! Faz tempo. Sou a Joana. O que precisar, a gente tem pouco, mas tem.'); }
  abreFala('Velha Joana', lin, () => escolhas('Velha Joana', [
    { txt: 'Negociar', f: () => abreLoja('joana') },
    { txt: q.escamados === 2 ? 'Dormir no galpão (de graça)' : 'Dormir no galpão (duas cunhas)', off: q.escamados !== 2 && corpo.cunhas < 2, f: () => {
      if (eu.need.sono < 0.3) { aviso('Você não está com sono.', 2); return; }
      if (q.escamados !== 2) { corpo.cunhas -= 2; som.moeda(); }
      eu.x = LUGAR.vila.x + 150; eu.y = LUGAR.vila.y - 250; dormir(true);
    } },
    { txt: 'Conversar', f: () => prosa('joana', 'Velha Joana', () => falaJoana(c)) },
    { txt: 'Até mais', f: () => {} },
  ]));
}
function entraTunel() {
  const p = TUNEL.chega;
  $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 120);
  Object.assign(eu, { sub: true, x: p.x, y: p.y, vx: 0, vy: 0, trava: null }); cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
  som.passo(false, false);
  if (!G.avisou.tunel) { G.avisou.tunel = 1; aviso(eu.corpo.lampiaoAceso && tem(eu.corpo, 'lampiao') ? 'Cheiro de ferro e de gente presa. Seu lampião pega pouco do escuro.' : 'Escuro de verdade. Um lampião aceso ajudaria (tecla do lampião no menu de controles).', 4.5); }
}
function saiTunel() {
  const p = TUNEL.boca;
  $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 120);
  Object.assign(eu, { sub: false, x: p.x, y: p.y + 70, vx: 0, vy: 0, trava: null }); cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
  aviso(escuridaoFora() > 0.5 ? 'O ar da noite, enfim.' : 'A luz de fora arde nos olhos.', 2);
}
// os amigos que andam com você descem e sobem junto
function segueNoTunel() {
  if (NOR.olhando()) return;   // v65: só a vista sai do farol; a companhia espera lá dentro
  COM.portas([...NOSSOS, CAO, merc()].filter(o => o && amigos().includes(o) && (o === CAO || o.modo === 'segue')));
}
function poePresos() {
  const livres = G.q.escamados === 2;
  ['sesh', 'varo'].forEach((id, i) => {
    const c = cidadao(id), j = M.jaulasT[i];
    if (livres) Object.assign(c, { preso: false, agachado: false, sub: false, jaula: null, x: LUGAR.vila.x + 820 + i * 80, y: LUGAR.vila.y + 200 - i * 50 });
    else Object.assign(c, { preso: true, agachado: true, sub: true, jaula: j, x: j.x + 4, y: j.y + 2 });
    j.img = livres ? IMG.jaula_aberta : IMG.jaula;
  });
}
function abreJaulas() {
  if (G.q.capataz < 2) { som.nao(); aviso(G.q.capataz ? 'O Capataz caiu, mas a chave ainda está no cinto dele. Reviste o Capataz.' : 'Cadeado grosso, das Correntes. A chave fica no cinto do Capataz, lá embaixo no pátio.', 4); return; }
  G.q.escamados = 2; som.missao(); mudaFama('moradores', 0.12);
  abreFala('Sesh', ['Aberta! Varo, levanta. Levanta!', 'A gente volta para a Vila do Trilho, para a Joana. Se passar lá, a casa é sua.'], soltaPresos);
}
function soltaPresos() { PRO.fato('soltou', { longe: true }); poePresos(); aprende('filhos'); tarefaFeita('Os Escamados das Correntes'); }
function abreCofre() {
  const q = G.q, corpo = eu.corpo;
  if (q.ancora >= 4) { aviso('O cofre está vazio. Só sobrou o cheiro de óleo velho.', 2.5); return; }
  if (!tem(corpo, 'chaveEstacao')) { som.nao(); aviso('Trancado. A fechadura tem a âncora do Reino gravada. A chave deve estar com quem cuidava da estação.', 4.5); return; }
  if (guarda(corpo.grade, 'meiaAncora', 1) > 0) { aviso('Não cabe na mochila. Abra espaço.'); return; }
  tira(corpo.grade, 'chaveEstacao', 1);
  corpo.cunhas += 30; q.ancora = 4; som.missao(); G.flash = 0.35;
  if (!G.lore.selo) aprende('selo');
  abreFala('O cofre do trem', ['A roda gira com um gemido. Dentro: papel que vira pó, cunhas velhas com a cara de um rei sem nome...', '...e, embrulhada num pano azul, a meia âncora de bronze. A outra metade do selo de Sefar.'],
    () => aviso('A meia âncora está na mochila. Quem vai ficar com ela? O Dimas, no bar do Ponto Final, sabe o que ela vale.', 5));
}
function falaQuadro(longe = false) {   // longe: os mesmos cartazes, pregados noutra região; quem cuida deles paga na hora
  const corpo = eu.corpo, q = G.q;
  for (const Q of QUADRO) if (!qd(Q.id)) q.quadro[Q.id] = 1;
  if (!q.quadroLido) { q.quadroLido = 1; setTimeout(() => novaTarefa('O Quadro do Ponto Final'), 400); }
  const nomeQ = longe ? 'Cartazes' : 'Quadro do Ponto Final', faltam = QUADRO.filter(Q => qd(Q.id) < 3).length;
  // uma lista para escolher o cartaz: com dez nomes, ler um por um virava um monte de botão apertado
  const cartaz = (Q, volta) => ({ txt: Q.nome, info: qd(Q.id) >= 3 ? 'pago' : Q.paga + ' cunhas', f: () => abreFala(nomeQ, [qd(Q.id) >= 3 ? 'PAGO: ' + Q.nome + '. Um risco de carvão em cima do rosto.' : 'PROCURA-SE: ' + Q.nome + '. ' + Q.onde[0].toUpperCase() + Q.onde.slice(1) + '. Vivo ou morto: ' + Q.paga + ' cunhas pela prova.'], volta) });
  const entrega = Q => ({ txt: 'Entregar a prova de ' + Q.nome + ' (' + Q.paga + ' cunhas)', off: !conta(corpo.grade, 'prova'), porque: 'A prova não está com você.', f: () => {
    tira(corpo.grade, 'prova', 1); corpo.cunhas += Q.paga; q.quadro[Q.id] = 3; som.moeda(); mudaFama('moradores', 0.05);
    abreFala(longe ? 'Quem cuida dos cartazes' : 'Guarda do Ponto Final', longe ? ['A prova confere. ' + Q.paga + ' cunhas. O Ponto Final acerta comigo depois.'] : ['Deixa eu ver... É dele mesmo. ' + Q.paga + ' cunhas, contadas.', 'Um a menos na estrada. O Ponto Final agradece.'], () => tarefaFeita('Procura-se: ' + Q.nome));
  } });
  const lista = fora => escolhas(nomeQ, [...(fora === longe ? QUADRO.filter(Q => qd(Q.id) === 2).map(entrega) : []), ...QUADRO.filter(Q => !!Q.longe === fora).map(Q => cartaz(Q, () => lista(fora))),
    { txt: fora ? 'Os da estrada do Ponto Final' : 'Os de terras longe', f: () => lista(!fora) }, { txt: 'Fechar', f: () => {} }]);
  abreFala(nomeQ, [faltam ? 'Papéis pregados um por cima do outro. Rosto, nome e quanto pagam pela prova.' : 'Todos os rostos têm um risco de carvão em cima.'], () => lista(longe));
}
function falaZuleica() {
  const q = G.q, corpo = eu.corpo, lin = [];
  if (G.suspeita === 'falou') { G.suspeita = false; lin.push('Sumiu coisa da minha caixa essa noite. Não tô dizendo que foi você.', 'Mas tô dizendo.'); }
  if (q.cantil === 0) { lin.push(...(raca().maquina ? ['Água do poço é de graça. Sei que você não bebe, mas essa chapa no sol dá para fritar ovo.', 'Me traz cinco pedaços de sucata e eu te dou um cantil, para você se molhar no caminho. Tem monte de ferro velho espalhado pelas dunas.'] : ['Água do poço é de graça. O resto se paga.', 'Me traz cinco pedaços de sucata e eu te dou um cantil. Tem monte de ferro velho espalhado pelas dunas.'])); q.cantil = 1; novaTarefa('O cantil da Zuleica'); }
  else if (q.cantil === 1) lin.push(conta(corpo.grade, 'sucata') >= 5 ? 'Esse barulho na sua mochila é sucata?' : 'Ainda nada? Os montes brilham de longe quando o sol bate.');
  else if (q.ferr === 1 && tem(corpo, 'ferramentas')) lin.push('Isso na sua mão é... é a minha caixa!');
  else if (q.ferr === 1) lin.push('Minha caixa vermelha está no acampamento do leste. Vai agachado, de noite, que eles dormem. Ou não vai sozinho.');
  else lin.push('Precisando de alguma coisa?');
  abreFala('Zuleica', lin, () => escolhas('Zuleica', [
    q.cantil === 1 && { txt: 'Entregar cinco pedaços de sucata', off: conta(corpo.grade, 'sucata') < 5, porque: 'Falta sucata.', f: () => {
      tira(corpo.grade, 'sucata', 5); guarda(corpo.grade, 'cantil'); corpo.agua = Math.max(corpo.agua || 0, 4); q.cantil = 2; som.missao(); tarefaFeita('O cantil da Zuleica');
      abreFala('Zuleica', ['Cinco pedaços. Conta certa. Toma o cantil, já cheio.', 'E escuta: os bandidos do leste levaram minha caixa de ferramentas. Se você trouxer de volta, te dou meu lampião.', 'São uns seis, com chefe e vigia. Não entra de peito aberto: vai agachado, de noite, ou com alguém do lado.'],
        () => { q.ferr = 1; novaTarefa('A caixa de ferramentas'); });
    } },
    q.ferr === 1 && tem(corpo, 'ferramentas') && { txt: 'Devolver a caixa de ferramentas', f: () => {
      tira(corpo.grade, 'ferramentas'); guarda(corpo.grade, 'lampiao'); corpo.cunhas += 6; q.ferr = 2; som.missao(); tarefaFeita('A caixa de ferramentas');
      abreFala('Zuleica', ['Inteira! Você é doido ou corajoso. Toma o lampião e umas cunhas.', 'À noite o deserto é outro. Com luz você enxerga... e é enxergado.']);
    } },
    ...entregas('zuleica'),
    { txt: 'Negociar', f: () => abreLoja('zuleica') },
    { txt: 'Conversar', f: () => prosa('zuleica', 'Zuleica', falaZuleica) },
    { txt: 'Até mais', f: () => {} },
  ]));
}
function falaCeleste() {
  const q = G.q, corpo = eu.corpo, lin = [];
  if (q.eng === 0) { lin.push('Ah, gente nova. Eu sou a Celeste. A água da torneira é de todo mundo.', 'A bomba da cisterna emperrou. Se achar uma engrenagem boa nos montes de ferro velho, me traz? Pago bem.'); q.eng = 1; novaTarefa('A engrenagem da Dona Celeste'); }
  else if (q.eng === 1 && tem(corpo, 'engrenagem')) lin.push('Isso brilhando na sua mão é uma engrenagem?');
  else if (q.eng === 1) lin.push('Nada de engrenagem ainda? Elas se escondem no fundo dos montes.');
  else lin.push('Senta, descansa. A esteira é sua quando quiser.');
  abreFala('Dona Celeste', lin, () => escolhas('Dona Celeste', [
    q.eng === 1 && tem(corpo, 'engrenagem') && { txt: 'Entregar a engrenagem', f: () => {
      tira(corpo.grade, 'engrenagem'); guarda(corpo.grade, 'carne', 2); G.esteiraGratis = true; q.eng = 2; som.missao(); tarefaFeita('A engrenagem da Dona Celeste');
      abreFala('Dona Celeste', ['Perfeita! Agora a bomba gira de novo.', 'Leva essa carne seca. E a esteira ali é sua, de graça, quando o sono bater.']);
    } },
    ...entregas('celeste'),
    conta(corpo.grade, 'carneCrua') > 0 && { txt: 'Assar a carne de calango (uma cunha cada)', off: corpo.cunhas < 1, f: () => {
      const n = Math.min(conta(corpo.grade, 'carneCrua'), corpo.cunhas);
      tira(corpo.grade, 'carneCrua', n); corpo.cunhas -= n; const sobra = guarda(corpo.grade, 'carneAssada', n); if (sobra) largaChao('carneAssada', sobra);
      som.missao(); abreFala('Dona Celeste', ['Calango! Meu pai caçava com estilingue.', 'Pronto, assadinho e com uma pitada de sal. Bom proveito.']);
    } },
    { txt: 'Negociar', f: () => abreLoja('celeste') },
    { txt: 'Conversar', f: () => prosa('celeste', 'Dona Celeste', falaCeleste) },
    { txt: 'Até mais', f: () => {} },
  ]));
}
// ---------- o mural de contratos da Ferrugem: serviços que mudam todo dia ----------
// Pagam bem mais que vender a mesma coisa na loja (é para isso que o minério existe), mas são poucos por dia.
const PLURAL = { sal: ['bloco de sal', 'blocos de sal'], ferro: ['minério de ferro', 'minérios de ferro'], cobre: ['minério de cobre', 'minérios de cobre'], carne: ['carne seca', 'carnes secas'] };
const PARA = { zuleica: 'à Zuleica, no Posto 7', celeste: 'à Dona Celeste, na Cisterna', armeiro: 'ao Mestre Ruço' };
// números por extenso: durante o jogo, nada de algarismo na tela (só nos menus)
const UNID = ['zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove'];
const DEZ = ['', '', 'vinte', 'trinta', 'quarenta', 'cinquenta', 'sessenta', 'setenta', 'oitenta', 'noventa'];
const CEM = ['', 'cento', 'duzentas', 'trezentas', 'quatrocentas', 'quinhentas', 'seiscentas', 'setecentas', 'oitocentas', 'novecentas'];
const extenso = n => n < 20 ? UNID[n] : n < 100 ? DEZ[n / 10 | 0] + (n % 10 ? ' e ' + UNID[n % 10] : '') : n === 100 ? 'cem' : n < 1000 ? CEM[n / 100 | 0] + (n % 100 ? ' e ' + extenso(n % 100) : '') : n < 1e6 ? (n < 2000 ? 'mil' : extensoF(n / 1000 | 0) + ' mil') + (n % 1000 ? (n % 1000 < 100 || n % 100 === 0 ? ' e ' : ' ') + extenso(n % 1000) : '') : String(n);
const extensoF = n => n === 1 ? 'uma' : n === 2 ? 'duas' : extenso(n);
const nomeQ = (id, q) => (id === 'carne' ? extensoF(q) : extenso(q)) + ' ' + PLURAL[id][q > 1 ? 1 : 0];
let proxContrato = 1;
function novoContrato() {
  const r = R();
  if (r < 0.25 && DON.temBandido()) { const q = 2 + (R() * 2 | 0); return { id: proxContrato++, tipo: 'caca', q, feitos: 0, paga: 14 * q, grupo: 'ferrugem' }; }
  const op = [['sal', 'zuleica', 3, 5], ['sal', 'celeste', 2, 4], ['ferro', 'armeiro', 2, 4], ['cobre', 'armeiro', 1, 2], ['carne', 'armeiro', 2, 3]][R() * 5 | 0];
  const q = op[2] + (R() * (op[3] - op[2] + 1) | 0);
  return { id: proxContrato++, tipo: 'entrega', item: op[0], q, para: op[1], paga: Math.round(ITENS[op[0]].val * q * 2 + 10), grupo: op[1] === 'armeiro' ? 'ferrugem' : 'moradores' };
}
const textoContrato = c => c.tipo === 'caca' ? 'Derrubar ' + extenso(c.q) + ' bandidos' + (G.donos && G.donos.brasaCaiu ? '' : ' do Brasa') + (c.feitos && c.feitos < c.q ? ' (falta' + (c.q - c.feitos > 1 ? 'm ' : ' ') + extenso(c.q - c.feitos) + ')' : '') : 'Levar ' + nomeQ(c.item, c.q) + ' ' + PARA[c.para];
function renovaMural() { G.contratos.oferta = [novoContrato(), novoContrato(), novoContrato()]; }
function falaMural() {
  const C = G.contratos, op = [];
  for (const c of C.aceitos.filter(c => c.tipo === 'caca' && c.feitos >= c.q)) op.push({ txt: 'Receber: ' + textoContrato(c) + ' (' + c.paga + ' cunhas)', f: () => pagaContrato(c, 'O guarda confere a sua história, anota no papel e paga.') });
  for (const c of C.oferta) op.push({ txt: 'Pegar: ' + textoContrato(c) + ' (paga ' + c.paga + ')', off: C.aceitos.length >= 2, porque: 'Dois serviços por vez. Termine um antes: estão anotados no Diário.', f: () => {
    C.oferta.splice(C.oferta.indexOf(c), 1); C.aceitos.push(c); som.menu();
    aviso('Contrato no Diário: ' + textoContrato(c) + '.', 3.5);
  } });
  op.push({ txt: 'Até mais', f: () => {} });
  const lin = [C.oferta.length ? 'Papéis pregados com prego torto. Serviço para quem precisa de cunhas.' : 'Hoje não sobrou papel nenhum. Amanhã pregam mais.'];
  const P = procAtual();
  if (P && G.dia >= G.proxProcurado) {
    lin.unshift('No meio, um cartaz grande: PROCURA-SE, VIVO. ' + P.nome + ', que ' + P.onde + '. Recompensa: ' + extensoF(P.paga) + ' cunhas, entregue aos guardas.');
    if ((G.q.procurado || 0) < G.presos + 1) { G.q.procurado = G.presos + 1; novaTarefa('Procura-se: ' + P.nome); }
  } else if (P) lin.unshift('O lugar do cartaz grande está vazio. Os guardas dizem que logo aparece outro.');
  if (C.aceitos.length >= 2) lin.push('Você já carrega dois contratos. Termine um antes de pegar outro.');
  abreFala('Mural da Ferrugem', lin, () => escolhas('Mural da Ferrugem', op));
}
function pagaContrato(c, fala) {
  G.contratos.aceitos.splice(G.contratos.aceitos.indexOf(c), 1);
  eu.corpo.cunhas += c.paga; som.missao(); mudaFama(c.grupo, 0.06);
  abreFala(c.tipo === 'caca' ? 'Mural da Ferrugem' : { zuleica: 'Zuleica', celeste: 'Dona Celeste', armeiro: 'Mestre Ruço' }[c.para], [fala, extensoF(c.paga).replace(/^./, m => m.toUpperCase()) + ' cunhas, como estava no papel.']);
}
function entregas(quem) {
  return G.contratos.aceitos.filter(c => c.tipo === 'entrega' && c.para === quem).map(c => ({
    txt: 'Entregar ' + nomeQ(c.item, c.q) + ' (contrato)', off: conta(eu.corpo.grade, c.item) < c.q, porque: 'Você ainda não tem tudo o que pediram.',
    f: () => { tira(eu.corpo.grade, c.item, c.q); pagaContrato(c, { zuleica: 'Sal bom, branquinho. Isso vira água na Ferrugem.', celeste: 'Ah, sal! A carne agora aguenta a semana.', armeiro: 'Isso aqui vira ferro de verdade. Bom trabalho.' }[quem]); },
  }));
}
// a oficina do Mestre Ruço: o minério vira arma melhor (é para isso que ele serve)
const REFINO = [
  { de: 0, ferro: 3, cobre: 0, cunhas: 20, txt: 'Refinar a arma da mão (3 de ferro e 20 cunhas)' },
  { de: 1, ferro: 3, cobre: 2, cunhas: 60, txt: 'Refinar para rara (3 de ferro, 2 de cobre e 60 cunhas)' },
];
function oficina() {
  const corpo = eu.corpo, it = corpo.eq.arma1, op = [];
  const r = it && !ITENS[it.id].ferramenta && !it.lend && REFINO.find(x => x.de === (it.rar || 0));
  if (r) op.push({ txt: r.txt, f: () => {
    if (conta(corpo.grade, 'ferro') < r.ferro || conta(corpo.grade, 'cobre') < r.cobre || corpo.cunhas < r.cunhas) {
      som.nao(); abreFala('Mestre Ruço', [r.cobre ? 'Para rara eu preciso de cobre. Tem veio verde perto da ossada... se tiver coragem.' : 'Sem ferro não tem refino. Minério de ferro, das pedras cor de ferrugem.', 'E cunhas, claro. Carvão não cai do céu.']); return;
    }
    tira(corpo.grade, 'ferro', r.ferro); tira(corpo.grade, 'cobre', r.cobre); corpo.cunhas -= r.cunhas;
    it.rar = (it.rar || 0) + 1;
    if (it.rar === 2 && !it.ef) { const efs = EFS_SORTE; it.ef = efs[R() * efs.length | 0]; }
    som.forja(); G.flash = 0.25;
    abreFala('Mestre Ruço', it.rar === 2 ? ['Fogo, martelo, água. Pronto.', 'Saiu ' + nomeIt(it).toLowerCase() + '. Esse ferro tem humor próprio.'] : ['Fogo, martelo, água. Pronto.', 'Mais fio, mais peso no lugar certo. Agora é ' + nomeIt(it).toLowerCase() + ' de verdade.']);
  } });
  if (conta(corpo.grade, 'ferro') >= 1) op.push({ txt: 'Fazer flechas (1 de ferro dá 8 flechas)', f: () => {
    tira(corpo.grade, 'ferro', 1); const sobra = guarda(corpo.grade, 'flecha', 8);
    if (sobra) largaChao('flecha', sobra); som.forja();
    abreFala('Mestre Ruço', ['Oito pontas. Pena de urubu é por minha conta.']);
  } });
  if (conta(corpo.grade, 'ferro') >= 2) op.push({ txt: 'Fazer flechas de ferro (2 de ferro dão 8 flechas)', f: () => {
    tira(corpo.grade, 'ferro', 2); const sobra = guarda(corpo.grade, 'flechaFerro', 8);
    if (sobra) largaChao('flechaFerro', sobra); som.forja();
    abreFala('Mestre Ruço', ['Quatro quinas cada uma. Essas acham a fresta sozinhas.']);
  } });
  return op;
}
function furtou(c) {
  c.furtadoDia = G.dia; if (!['ferrugem', 'arca', 'quartel', 'forte'].includes(c.dono)) PRO.fato('furto');
  const loja = G.lojas[c.dono], achou = [];
  for (let k = 0; k < 2 && loja.grade.l.length; k++) {
    const e = loja.grade.l[R() * loja.grade.l.length | 0], it = e.it, pilha = ITENS[it.id].max && !it.rar;
    const leva = pilha ? Math.min(it.q, 1 + (R() * 3 | 0)) : 1;
    if (!pilha) loja.grade.l.splice(loja.grade.l.indexOf(e), 1);
    const sobra = pilha ? guarda(eu.corpo.grade, it.id, leva) : guardaIt(eu.corpo.grade, it);
    if (sobra >= leva) { if (!pilha) loja.grade.l.push(e); continue; }
    if (pilha) { it.q -= leva - sobra; if (it.q <= 0) loja.grade.l.splice(loja.grade.l.indexOf(e), 1); }
    achou.push(nomeIt(it).toLowerCase());
  }
  if (c.dono === 'zuleica') { const n = 1 + (R() * 4 | 0); eu.corpo.cunhas += n; achou.push('umas cunhas'); G.suspeita = true; }
  som.moeda();
  aviso(achou.length ? 'Você pega ' + achou.join(' e ') + '. Ninguém viu.' : 'O caixote estava quase vazio.', 3);
}
function pegoFurtando(c) {
  eu.estado = 'livre'; eu.acao = null; c.furtadoDia = G.dia;
  const multa = Math.ceil(eu.corpo.cunhas / 2); eu.corpo.cunhas -= multa;
  mudaFama('ferrugem', -0.35); som.alerta(); G.tremor = 0.2;
  abreFala('Guarda da Ferrugem', ['Ei! Larga isso, ladrão!', multa ? 'A multa é metade do que você carrega. E some da minha frente.' : 'Nem uma cunha você tem. Some daqui.'], () => {
    const n = 30; if (eu.corpo.cunhas >= n) escolhas('Guarda da Ferrugem', [{ txt: 'Ir embora', f: jogaFora }, { txt: 'Pôr mais trinta cunhas na mão dele', f: () => { eu.corpo.cunhas -= n; som.moeda(); mudaFama('ferrugem', 0.3); abreFala('Guarda da Ferrugem', ['...', 'Que ladrão? Não vi ladrão nenhum.']); } }]); else jogaFora();
  });
}
// v61: pego com a mão na caixa, a Ferrugem carrega você para longe do posto
function jogaFora() {
  $('escuro').classList.add('on'); setTimeout(() => $('escuro').classList.remove('on'), 260); passaTempo(30);
  Object.assign(eu, { x: LUGAR.ferrugem.x + 200, y: LUGAR.ferrugem.y + 1250, vx: 0, vy: 0, agachado: false, trava: null }); empurra(eu, M.coisas, []); cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2; som.acerto(0.6, false);
  DES.lembra('A Ferrugem me pegou com a mão na caixa. Fui carregado pelos braços e largado na areia.'); aviso('Dois guardas te levam pelos braços e te largam na areia, longe do posto.', 4);
}
function soltaCarregado(acordou) {
  const b = eu.carrega; eu.carrega = null; if (!b) return;
  b.carregado = false; b.x = eu.x + 30; b.y = eu.y + 10;
  if (acordou) {
    Object.assign(b, { caido: false, vida: 0.5, estado: 'livre', acao: null, ia: 'luta', viu: 1.4, acorda: 0 });
    som.grito(); G.tremor = 0.2; aviso('O ' + b.nome + ' acorda nas suas costas e se solta!', 3);
  }
}
function entregaProcurado(b, gd) {
  eu.carrega = null; if (gd) { gd.ang = angDe(eu.x - gd.x, eu.y - gd.y); gd.dir = dirDe(gd.ang); }
  Object.assign(b, { carregado: false, oculto: true, caido: true, revistado: true });
  const P = procAtual();
  G.presos++; G.proxProcurado = G.dia + 2; eu.corpo.cunhas += P.paga; mudaFama('ferrugem', 0.2); som.paga(); tarefaFeita('Procura-se: ' + P.nome);
  const valor = extensoF(P.paga); const doPF = gd && gd.id === 'guardaPF';
  abreFala(gd ? gd.nome : 'Guarda da Ferrugem', [doPF ? 'O ' + P.nome + '! Achei que ele ia sumir no oeste para sempre. Tem cartaz dele em tudo quanto é parede.' : 'Olha só quem chegou! O ' + P.nome + '.', valor[0].toUpperCase() + valor.slice(1) + ' cunhas, como no cartaz. ' + (doPF ? 'Eu mando a conta para a Ferrugem.' : 'A Ferrugem paga o que promete.')]);
}
// abriu a jaula: quem estava dentro passa a andar com você
function soltaJoca(jaula = M.jaula, pago = false) {
  const j = NOSSOS.find(o => o.jaula === jaula) || joca; if (!j.preso) return;
  Object.assign(j, { preso: false, agachado: false, modo: 'segue', x: jaula.x, y: jaula.y + 46 });
  jaula.img = IMG.jaula_aberta; jaula.usa = null; som.quebra();
  PRO.fato('soltou', { so: j === joca ? 'joca2' : 'joca' });
  const fim = () => aviso('O ' + j.nome + ' tem mochila própria e aceita ordens de combate: fale com ele, ou ' + (E.usaPad ? 'segure ' : 'aperte ') + tecla('O', 'Select') + '.', 5);
  if (j === joca2) {
    if (!pago) mudaFama('guilda', 0.1);   // (quem pagou o bando não ofende o bando)
    abreFala('Joca', [pago ? 'Você pagou? De verdade? A Guilda ofereceu um saco de sal. Vazio.' : 'Devagar com esse ferro... Isso. Abriu.', 'Joca. Eu levava carga para a Guilda, até o Cascalho parar a caravana na estrada do sul.', 'Pediram resgate. A Guilda respondeu que carregador tem muito.', !joca.preso && !joca.oculto && dist(joca, j) < 900 ? 'Deixa eu andar com vocês. Eu carrego peso e sei bater. E você, das escamas: pode ficar tranquilo, eu não conto para ninguém.' : 'Deixa eu andar com você. Eu carrego peso e sei bater, se me arrumar com o que bater.'], fim);
    return;
  }
  if (!G.q.joca) { G.q.joca = 1; tarefaFeita('O preso do acampamento'); }
  confia(0.05);   // os Filhos do Sal ficam sabendo
  abreFala('Sarko', [eu.raca === 'escamado' ? 'Escama? Aqui? ...Achei que era a sede falando.' : 'Abriu. Achei que vinha me comprar.', 'Sarko. Eu puxava sal na fila das Correntes. O Brasa me tomou no caminho, para me vender de volta.', 'Eu te devo uma porta. Carrego peso, sei bater e vejo bem com o olho que sobrou.', 'Só te aviso: as Correntes não esquecem o que perderam. Se virem escama solta do seu lado, vêm atrás dos dois.'], fim);
}
const DITO = {   // como cada um responde
  joca: { segue: 'Vai na frente. Eu cuido das costas.', espera: 'Esperei, como você pediu.', fica: 'Espero. Pedra também espera.', vem: 'Vamos.', gole: 'Hm. Água sem sal. Ainda estranho.', arma: a => a + '. Faz tempo que não me deixavam segurar uma.', guarda: 'Vou cuidar bem.' },
  joca2: { segue: 'Pode ir na frente. Eu cuido das costas.', espera: 'Tô esperando, como você pediu.', fica: 'Tá. Não demora.', vem: 'Bora.', gole: 'Ah... obrigado. Tava com a língua colada.', arma: a => 'Agora sim. ' + a + ' na mão é outra conversa.', guarda: 'Vou cuidar bem dela.' },
};
function falaJoca(joca = NOSSOS[0]) {
  if (joca.foi) return PRO.falaFora(joca);
  const N = joca.nome, D = DITO[joca.nosso], corpo = eu.corpo, armas = corpo.grade.l.filter(e => ITENS[e.it.id].tipo === 'arma' && !ITENS[e.it.id].ferramenta && !ITENS[e.it.id].soEu).sort((a, b) => armaDoItem(b.it).dano - armaDoItem(a.it).dano);
  abreFala(N, PRO.cumprimenta(joca) || [joca.J.estado() || D[joca.modo]], () => escolhas(N, [
    PRO.oQueFoi(joca, () => falaJoca(joca)),
    joca.modo === 'segue' ? { txt: 'Espera aqui', f: () => { joca.modo = 'espera'; abreFala(N, [D.fica]); } }
      : { txt: 'Vem comigo', f: () => { joca.modo = 'segue'; abreFala(N, [D.vem]); } },
    { txt: 'Ordens de combate', info: TATICAS[joca.tatica || 'junto'][0], f: () => ordensDe(joca) },
    ...subir(joca),
    { txt: 'Abrir a mochila dele', f: () => mochilaDoJoca(joca) },
    joca.need.sede > 0.3 && corpo.agua > 0 && { txt: 'Dar um gole do seu cantil', f: () => { corpo.agua--; joca.need.sede = Math.max(0, joca.need.sede - 0.35); som.bebe(); PRO.fato('gole', { so: joca.nosso }); abreFala(N, [D.gole]); } },
    armas.length && !ehArco(armas[0].it) && (!joca.corpo.eq.arma1 || armaDoItem(armas[0].it).dano > armaDoItem(joca.corpo.eq.arma1).dano) && { txt: 'Dar ' + nomeIt(armas[0].it).toLowerCase(), f: () => {
      const e = armas[0]; corpo.grade.l.splice(corpo.grade.l.indexOf(e), 1);
      const velha = joca.corpo.eq.arma1; joca.corpo.eq.arma1 = e.it;
      if (velha && guardaIt(joca.corpo.grade, velha) > 0 && guardaIt(corpo.grade, velha) > 0) largaChao(velha.id, 1, velha);
      armaPraTatica(joca); som.menu(); abreFala(N, [D.arma(nomeIt(e.it)), velha ? 'A velha eu guardo na mochila.' : D.guarda]);
    } },
    !PRO.humor(joca).n && { txt: 'Conversar', f: () => prosa(joca.nosso, N, () => falaJoca(joca)) },
    { txt: 'Até mais', f: () => {} },
  ].filter(Boolean)));
}
function falaArmeiro() {
  const q = G.q, corpo = eu.corpo, lin = [];
  if (G.fama('ferrugem') < -0.5) { abreFala('Mestre Ruço', ['Ladrão aqui não compra, não vende e não conversa.', 'Faz alguma coisa boa por essa terra e depois a gente vê.']); return; }
  if (G.fama('ferrugem') > 0.45 && !G.avisou.rucoAmigo) { G.avisou.rucoAmigo = 1; lin.push('O povo fala de você por aqui. Pra você, preço de amigo.'); }
  if (G.lendas.brasaViva === 2 && q.chefe < 3) { lin.push('Os guardas pegaram o Brasa quase na porta daqui. E olha o que veio com ele: a minha maça.', 'O prêmio ficou com eles. É de quem derruba.'); q.chefe = 3; }
  else if (q.chefe === 0 && G.donos.brasaCaiu) { lin.push('Então é verdade. O Brasa caiu, e foi pela sua mão. Aquela maça de ferro era minha, sabia?', 'Eu ia pagar para alguém fazer isso. Pago você.'); q.chefe = 2; }
  else if (q.chefe === 0) { lin.push('Andarilho com faca de cozinha. Que coragem.', 'Tem um chefe de bandido no leste, o Brasa, com uma maça de ferro que era minha. Derruba ele e eu te pago bem.'); q.chefe = 1; novaTarefa('O Brasa'); }
  else if (q.chefe === 1) lin.push('O Brasa ainda anda por aí? Ele bate devagar, mas bate muito. Rola para o lado, não para trás.');
  else if (q.chefe === 2) lin.push('Dizem que o Brasa caiu. Foi você?');
  else lin.push('Volta quando tiver cunha. Ferro não se dá.');
  abreFala('Mestre Ruço', lin, () => escolhas('Mestre Ruço', [
    q.chefe === 2 && { txt: 'Contar do Brasa', f: () => {
      corpo.cunhas += 25; q.chefe = 3; som.missao(); tarefaFeita('O Brasa');
      abreFala('Mestre Ruço', ['Ha! Bem feito para ele. Toma, vinte e cinco pedaços, como combinado.', 'E pode ficar com a maça, se achou. Eu já fiz outra melhor.']);
    } },
    q.ancora === 4 && tem(corpo, 'meiaAncora') && { txt: 'Entregar a meia âncora de bronze', f: () => {
      tira(corpo.grade, 'meiaAncora', 1); corpo.cunhas += 120; q.ancora = 5; som.missao(); G.flash = 0.3;
      abreFala('Mestre Ruço', ['...Bronze do Reino. Olha o corte: encaixa certinho na metade do Senhor.', 'Ele vai saber o seu nome. Toma, cento e vinte cunhas. A Ferrugem não esquece quem ajuda.'], () => { tarefaFeita('A meia âncora'); setTimeout(() => { mudaFama('ferrugem', 0.3); mudaFama('moradores', -0.15); }, 4400); });
    } },
    G.lendas.brasaViva === 2 && { txt: 'Comprar a maça que era do Brasa (quatrocentas e vinte cunhas)', off: corpo.cunhas < 420, porque: 'Faltam cunhas.', f: () => {
      const m = novaLendaria('brasaViva'); corpo.cunhas -= 420; G.lendas.brasaViva = 1; som.moeda(); if (guardaIt(corpo.grade, m) > 0) largaChao(m.id, 1, m);
      abreFala('Mestre Ruço', ['Dói vender isso duas vezes na vida.', 'Cuidado com o cravo. O carvão nunca apagou.']);
    } },
    ...entregas('armeiro'), ...FAC.opcoes('ferrugem', () => falaArmeiro()),
    { txt: 'Negociar', f: () => abreLoja('ferrugem') },
    ...oficina(), ...MEMB.opcoes({ nome: 'Mestre Ruço' }, 'ruco', falaArmeiro),
    { txt: 'Conversar', f: () => prosa('armeiro', 'Mestre Ruço', falaArmeiro) },
    { txt: 'Até mais', f: () => {} },
  ]));
}
// a mesma conversa com quem é da raça de que se fala: [quem][raça][número da fala]
const PROSA_RACA = {
  kesh: { escamado: { 0: ['Aqui dentro chamam a gente de Escamado. Já cansei de corrigir. Entre nós: que o sal te guarde, irmandade.'], 2: ['Você cresceu nas fendas? Eu saí de lá faz tempo. Ainda sonho com a água cantando.'], 3: ['Os da Arca me chamavam de bicho. A você também, imagino. Hoje pagam caro para eu levar gente pelo sal.', 'O mundo dá voltas. Igual cauda.'] },
    casco: { 0: ['Chamam a gente de Escamado, e você, de lata. A gente se chama de Filhos do Sal. E vocês, se chamam de quê?'] } },
  ishka: { escamado: { 1: ['Está trocando a escama? Óleo de semente nas costas. Dói menos.'] } },
  pequi: { escamado: { 0: ['O sol não cega a gente. Os outros nem imaginam o que a gente vê daqui.'] } },
};
function prosa(quem, nome, volta) {
  { const a = SEG.antes(quem) || PES.antes(quem); if (a) return abreFala(nome, a, volta); }
  const l = PROSA[quem], i = (G.conversa[quem] || 0) % l.length; G.conversa[quem] = (G.conversa[quem] || 0) + 1;
  aprende(LORE_CONVERSA[quem], nome);
  abreFala(nome, ((PROSA_RACA[quem] || {})[eu.raca] || {})[i] || l[i], PRO.perguntas(quem, nome, volta) || volta);
}
// missões sutis (regra do Caio): nada de "nova tarefa" na tela. Quem quiser lembrar da conversa, acha no Diário.
function novaTarefa() { IMS.anotou(); }   // v58: um risco de lápis e o caderninho no canto
// fama com cada grupo (de -1 a 1): muda preço, conversa e o que deixam você fazer. Só aparece em palavras.
const FAMA = [[-0.5, 'Odiado'], [-0.15, 'Malvisto'], [0.15, 'Desconhecido'], [0.45, 'Conhecido'], [0.75, 'Respeitado'], [9, 'Amigo da casa']];
const palavraFama = v => FAMA.find(([lim]) => v < lim)[1];
const GRUPOS = [['ferrugem', 'Na Ferrugem', 'simbolo_ferrugem', 'Na Ferrugem'], ['moradores', 'Com os moradores', 'simbolo_cidades_livres', 'Com os moradores'],
  ['imperio', 'Com o Império da Arca', 'simbolo_imperio', 'Com o Império'], ['bandidos', 'Entre os bandidos', 'simbolo_bandidos', 'Entre os bandidos'],
  ['fendas', 'Com os Filhos do Sal', 'simbolo_filhos_do_sal', 'Com os Filhos do Sal'], ['guilda', 'Com a Guilda', 'simbolo_guilda', 'Com a Guilda das Caravanas'], ['peregrinos', 'Com os Peregrinos', 'simbolo_peregrinos', 'Com os Peregrinos']];
// v54: quem se dá mal com quem. Subir (ou cair) com um mexe um pouco com o outro, sem aviso.
const RIVAL = { guilda: ['bandidos', 0.3], fendas: ['imperio', 0.25], ferrugem: ['imperio', 0.2], imperio: ['ferrugem', 0.2] };
function fama() { return GRUPOS.map(([k, n]) => [n, FAC.posto(k) ? FAC.posto(k)[0].toUpperCase() + FAC.posto(k).slice(1) : palavraFama(G.rep[k])]); }
function mudaFama(grupo, d) {
  if (semRosto(eu.corpo) && !FAC.e(grupo)) return;   // de rosto coberto ninguém sabe quem fez, nem de bem nem de mal
  const antes = palavraFama(G.rep[grupo]);
  G.rep[grupo] = clamp(G.rep[grupo] + d, -1, 1); FAC.mexeu(grupo, d);
  { const v = RIVAL[grupo]; if (v) G.rep[v[0]] = clamp(G.rep[v[0]] - d * v[1], -1, 1); }
  const agora = palavraFama(G.rep[grupo]);
  if (agora !== antes) aviso((GRUPOS.find(g => g[0] === grupo) || [0, 0, 0, grupo])[3] + ', agora você é: ' + agora.toLowerCase() + '.', 3.5);
}
const FAMA_TAREFA = { 'Os Escamados das Correntes': ['moradores', 0.1], 'Procura-se: Dente-de-Ferro': ['moradores', 0.05], 'Procura-se: Zé Faísca': ['moradores', 0.05], 'Procura-se: Rato do Sal': ['moradores', 0.05], 'O cantil da Zuleica': ['moradores', 0.1], 'A caixa de ferramentas': ['moradores', 0.15], 'A engrenagem da Dona Celeste': ['moradores', 0.15], 'O Brasa': ['ferrugem', 0.2], 'O preso do acampamento': ['moradores', 0.1] };
function tarefaFeita(nome) {
  if (FAMA_TAREFA[nome]) setTimeout(() => mudaFama(...FAMA_TAREFA[nome]), 4300);
  if (G.q.cantil === 2 && G.q.ferr === 2 && G.q.eng === 2 && G.q.chefe === 3) setTimeout(() => aviso('Todo mundo entre o Posto Sete e a Ferrugem já sabe o seu nome.', 4.5), 4200);
}

// retrato de quem fala: o rosto recortado do próprio desenho, de frente
const RETRATO = { 'Zuleica': 'zuleica', 'Zuleica, lá de dentro': 'zuleica', 'Dona Celeste': 'celeste', 'Mestre Ruço': 'ruco', 'Guarda da Ferrugem': 'guarda_ferrugem',
  'Sarko': 'sarko', 'Joca': 'joca', 'Tonha': 'tonha', 'Velho Anselmo': 'anselmo', 'Irmã Vela': 'irma_vela', 'Dimas, o desertor': 'dimas', 'Mirela da caravana': 'mirela',
  'Ferreiro Bento': 'bento', 'Seu Lauro': 'lauro', 'Dona Íris': 'iris', 'Guarda do Ponto Final': 'guarda_pf', 'Kesh': 'kesh', 'Ishka': 'ishka', 'Biscoito': 'biscoito', 'O Cobrador do Dízimo': 'cobrador' };
// o rosto recortado da folha própria de alguém, de frente, num quadro de t por t pixels (false: a folha ainda não chegou)
function rostoDaArte(cx, p, t) {
  const D = p && desenhoDe(p, 'parado', 0); if (!D) return false;
  const u = 32 * D.A.d, x = Math.round(D.A.ox + (D.anc.cab[0] * (D.A.vira ? -1 : 1) - 16) * D.A.d) - D.k[4], y = Math.round(D.A.oy + (D.anc.cab[1] - 20) * D.A.d) - D.k[5];
  cx.imageSmoothingEnabled = t < u; cx.clearRect(0, 0, t, t);
  const x0 = Math.max(0, x), y0 = Math.max(0, y), w = Math.min(D.k[2], x + u) - x0, h = Math.min(D.k[3], y + u) - y0, e = t / u;
  cx.drawImage(D.k.img || D.A.img, D.k[0] + x0, D.k[1] + y0, w, h, (x0 - x) * e, (y0 - y) * e, w * e, h * e);
  return true;
}
function rosto(quem) {
  const foto = $('falaFoto');
  if (RETRATO[quem]) { foto.src = urlRetrato(RETRATO[quem]); foto.classList.remove('sem'); $('falaRosto').classList.add('sem'); return; }
  foto.classList.add('sem');
  const c = $('falaRosto'), r = c.getContext('2d');
  const P = { 'Zuleica': ['zuleica'], 'Zuleica, lá de dentro': ['zuleica'], 'Dona Celeste': ['celeste'], 'Mestre Ruço': ['andarilho', armeiro.roupa],
    'Guarda da Ferrugem': ['andarilho', ROUPA_FERRUGEM], 'Sarko': ['escamado', ROUPA_JOCA], 'Joca': ['andarilho', ROUPA_JOCA2] }[quem] || (c2 => c2 && [c2.folha, c2.roupa])(cidadaos.find(n => n.nome === quem));
  const dono = gente.find(p => p.arte && p.nome === quem);
  c.classList.toggle('sem', !P && !dono);
  if (dono && rostoDaArte(r, dono, 64)) return;
  if (!P) return;
  const F = FOLHA[P[0]], qd0 = quadroComRoupa(P[0], P[1] || {}, F.col.parado, 0), a = EXTRAS_INFO.ancoras.baixo.parado.cab;
  const cx = F.ox + Math.round(a[0]), cy = F.oy + Math.round(a[1]) + 4;
  r.imageSmoothingEnabled = false; r.clearRect(0, 0, 64, 64);
  if (qd0.img === VAZIO) { setTimeout(() => { if (G.fala && G.fala.quem === quem) rosto(quem); }, 400); return; }
  r.drawImage(qd0.img, qd0.x + cx - 32, qd0.y + cy - 30, 64, 64, 0, 0, 64, 64);
}
function abreFala(quem, linhas, depois) {
  linhas = SAB.junta(quem, linhas).map(l => PES.trata(l));
  SEG.ouve(linhas);
  rosto(quem);
  { const p = gente.find(n => n.nome === quem); G.fala = { quem, linhas, i: 0, depois, letras: 0, voz: p || RETRATO[quem] ? vozDe(quem, p ? p.folha : '') : undefined }; }
  $('falaQuem').textContent = quem; $('fala').classList.add('on'); $('dica').classList.remove('on');
  eu.alvoMouse = null; eu.quer = null; eu.vx = eu.vy = 0; eu.anda = false;
}
function fechaFala() { $('fala').classList.remove('on'); G.fala = null; }
function falaPasso(dt) {
  const f = G.fala, linha = f.linhas[f.i];
  const antes = Math.floor(f.letras); f.letras = Math.min(linha.length, f.letras + dt * 50);
  if (Math.floor(f.letras) !== antes && Math.floor(f.letras) % (f.voz ? f.voz.cada : 3) === 0 && linha[Math.floor(f.letras) - 1] !== ' ') som.fala(f.voz);
  $('falaTexto').textContent = linha.slice(0, Math.floor(f.letras));
  botao('falaBotao', 'ok');
  if ((E.apertou.has('Escape') || E.pad.aperta.has(1)) && !f.linhas.evento) { limpa(); fechaFala(); if (f.depois) f.depois(); return; }   // Esc ou B pula a conversa até as escolhas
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

// ---------- menus em HTML (pausa, escolhas, saves): controle, teclado e mouse ----------
function abreMenu(m) {
  G.menu = { sel: 0, espera: 0.15, nasceu: performance.now(), ...m };
  $('dica').classList.remove('on');
  const opc = (m.opcoes || []).filter(Boolean);
  G.menu.opcoes = opc;
  $('menuTitulo').textContent = m.titulo || '';
  $('menuExtra').innerHTML = m.html || '';
  const caixa = $('menuOpcoes'); caixa.innerHTML = '';
  opc.forEach((o, i) => {
    const b = document.createElement('button');
    b.innerHTML = (o.foto ? `<img class="foto" src="${o.foto}" alt="">` : o.icone ? `<img src="${ICONE[o.icone].url}">` : '') + `<span>${o.txt}</span>` + (o.info ? `<small>${o.info}</small>` : '');
    if (o.off) b.classList.add('off');
    b.onmouseenter = () => { G.menu.sel = i; marcaMenu(); };
    b.onclick = ev => { if (ev.detail > 1 && performance.now() - G.menu.nasceu < 600) return; escolhe(i); };   // o segundo clique de um clique duplo não vale no menu que acabou de abrir
    caixa.appendChild(b);
  });
  $('menu').classList.add('on'); $('menu').dataset.tipo = m.tipo || '';
  $('menu').classList.toggle('fixo', opc.some(o => o.desc));   // menu com descrições: largura fixa, para não mudar de tamanho
  G.menu.sel = Math.min(m.sel || 0, Math.max(0, opc.length - 1));
  marcaMenu();
  if (m.aoAbrir) m.aoAbrir();
}
function marcaMenu() {
  const m = G.menu;
  $('menuOpcoes').querySelectorAll('button').forEach((b, i) => b.classList.toggle('sel', i === m.sel));
  if (m.aoMarcar) m.aoMarcar(m.sel);
  const o = m.opcoes[m.sel];
  $('menuRodape').textContent = (o && o.desc) || m.rodape || '';
}
function fechaMenu() { if (document.activeElement.blur) document.activeElement.blur(); $('menu').classList.remove('on'); G.menu = null; }
function escolhe(i) {
  const o = G.menu && G.menu.opcoes[i];
  if (!o) return;
  if (o.off) { som.nao(); const q = motivo(o); if (q) aviso(q, 2); return; }
  som.menu(); if (G.menu.tipo === 'escolha' && eu.cara && !eu.cara.antiga) for (let k = 0; k < 3; k++) setTimeout(() => som.fala(PES.voz()), k * 85);   // você respondendo
  if (!o.manter) fechaMenu();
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
  const L = m.tipo === 'botoes' ? 10 : m.tipo === 'opcoes' ? 8 : 0; if (L && (A.esq() || A.dir())) { m.sel = (m.sel + (m.sel < L ? L : -L)) % n;   // duas colunas
    if (m.sel >= n) m.sel = n - 1; marcaMenu(); som.menu(); }
  if (n && A.ok() && document.activeElement.tagName !== 'TEXTAREA') { escolhe(m.sel); return; }
  const naCaixa = document.activeElement.tagName === 'TEXTAREA';
  if (A.volta() && (!naCaixa || E.apertou.has('Escape') || E.pad.aperta.has(1))) { som.menu(); const v = m.aoVoltar; fechaMenu(); if (v) v(); }
}
function escolhas(quem, opcoes, rodape = '') { abreMenu({ titulo: quem, opcoes: BIO.mais(quem, opcoes), tipo: 'escolha', rodape }); }

// ---------- menu do personagem (abas) ----------
const CONTROLES = '<table id="controles"><tr><th></th><th>Teclado e mouse</th><th>Controle</th></tr>' +
  '<tr><td>Andar</td><td>WASD, setas ou clique</td><td>Analógico ou direcional</td></tr>' +
  '<tr><td>Correr</td><td>Shift</td><td>B (segurar)</td></tr>' +
  '<tr><td>Rolar</td><td>Espaço</td><td>B (um toque)</td></tr>' +
  '<tr><td>Golpe (combo)</td><td>J ou clique no inimigo</td><td>A</td></tr>' +
  '<tr><td>Golpe forte (segure para carregar)</td><td>K</td><td>X</td></tr>' +
  '<tr><td>Golpe de corrida</td><td>J correndo</td><td>A correndo</td></tr>' +
  '<tr><td>Arco: puxar e soltar</td><td>J ou K, segurando</td><td>A ou X, segurando</td></tr>' +
  '<tr><td>Bloquear (na hora certa apara)</td><td>L ou botão direito</td><td>RB</td></tr>' +
  '<tr><td>Travar a mira</td><td>Q ou botão do meio</td><td>R3</td></tr>' +
  '<tr><td>Trocar a arma (mão e costas)</td><td>F</td><td>L3 (apertar o analógico esquerdo)</td></tr>' +
  '<tr><td>Agachar</td><td>C</td><td>LB</td></tr>' +
  '<tr><td>Usar: catar, minerar, falar, furtar, carregar e largar um corpo</td><td>E ou clique</td><td>Y</td></tr>' +
  '<tr><td>Escolher o que pegar de quem caiu</td><td>Segurar E ou o clique</td><td>Segurar Y</td></tr>' +
  '<tr><td>Riscar o mapa: põe e tira a marca, troca o desenho</td><td>Enter ou clique, U ou botão direito</td><td>A, X</td></tr>' +
  '<tr><td>Menu do personagem</td><td>Tab ou I</td><td>Select</td></tr>' +
  '<tr><td>Ordens para a equipe (quem anda com você)</td><td>O</td><td>Segurar Select</td></tr>' +
  '<tr><td>Construir: fogueira, tenda, estaca e as obras da base</td><td>B</td><td>Segurar Select</td></tr>' +
  '<tr><td>Mapa</td><td>M</td><td>RT no zoom mais longe</td></tr>' +
  '<tr><td>Zoom</td><td>Roda do mouse, X e Z</td><td>LT e RT</td></tr>' +
  '<tr><td>Pausa</td><td>Esc</td><td>Start</td></tr>' +
  '<tr><td>Contador de fps e pior travada</td><td>F3</td><td></td></tr></table>';
// com botões trocados, a tabela mostra os de agora
const controlesHTML = () => CONTROLES.replace(/<td>([^<]*)<\/td><td>([^<]*)<\/td><td>([^<]*)<\/td>/g, (_, q, t, p) => `<td>${q}</td><td>${t.replace('WASD', () => ['W', 'A', 'S', 'D'].map(l => letra(l)).join(letra('W').length > 1 ? ' ' : '')).replace(/(^|[ ,])(Espaço|Shift|Ctrl|Tab|Esc|Enter|[A-Z])(?=$|[ ,])/g, (_, a, l) => a + letra(l))}</td><td>${letra(p, true)}</td>`);
// ---------- v44: a casa própria (aluguel ou compra), a cama, o baú e a bancada; o fio das armas ----------
const temCasa = () => !!G.casa && (G.casa.dono || G.casa.ate > G.dia);
const diasEmPalavra = n => n <= 0 ? 'hoje' : n === 1 ? 'amanhã' : 'daqui a ' + (['', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'catorze'][n] || 'muitos') + ' dias';
const CASA_MAT = [['sucata', 12], ['lenha', 6]], CASA_PRECO = 600, CASA_ALUGUEL = 45;
function alugaCasa() {
  const corpo = eu.corpo, novo = !temCasa();
  corpo.cunhas -= CASA_ALUGUEL; som.moeda();
  G.casa = { dono: false, ate: Math.max(G.dia, temCasa() ? G.casa.ate : G.dia) + 7, avisou: 0 };
  abreFala('Tonha', novo ? ['A casa de barro na rua de baixo, a da porta azul. Era do meu falecido.', 'Tem cama, um baú que tranca e a bancada dele, com pedra de afiar. O telhado tem um buraco, mas não chove aqui mesmo.', 'Sete dias. A chave fica com você.'] : ['Mais sete dias. O aluguel vence ' + diasEmPalavra(G.casa.ate - G.dia) + '.'],
    () => { if (novo) { G.q.casa = 1; aviso('A casa fica perto da rua de baixo, a sudeste do poço. A placa do lado da porta é a entrada.', 4.5); } });
}
function compraCasa() {
  const corpo = eu.corpo, falta = CASA_MAT.filter(([id, n]) => conta(corpo.grade, id) < n);
  if (falta.length || corpo.cunhas < CASA_PRECO) {
    abreFala('Tonha', ['Quer a casa pra sempre? Conserta o telhado e paga o papel.', 'Me traz doze sucatas e seis lenhas, mais seiscentas cunhas pro cartório da praça. Meu sobrinho faz o serviço.',
      falta.length ? 'Ainda falta ' + falta.map(([id]) => ITENS[id].nome.toLowerCase()).join(' e ') + '.' : 'Faltam cunhas.']);
    return;
  }
  for (const [id, n] of CASA_MAT) tira(corpo.grade, id, n);
  corpo.cunhas -= CASA_PRECO; som.missao();
  G.casa = { dono: true, ate: 0 }; G.q.casa = 2;
  abreFala('Tonha', ['Papel passado. A casa da porta azul é sua, de verdade.', 'O que ficar no baú fica lá, nem o Cobrador mexe.'], () => { tarefaFeita('A casa da porta azul'); mudaFama('moradores', 0.08); });
}
function fimDoAluguel() {
  if (!G.casa || G.casa.dono || G.casa.avisou || G.casa.ate > G.dia) return;
  G.casa.avisou = 1;
  setTimeout(() => aviso('O aluguel da casa venceu. A Tonha guarda a chave, e o baú, até você pagar de novo.', 4.5), 600);
}
function falaCasa() {
  if (!temCasa()) {
    abreFala('Placa na porta azul', G.casa ? ['Um cadeado novo na porta. Recado da Tonha: "Aluguel vencido. Suas coisas estão guardadas. Passa no bar."'] :
      ['ALUGA-SE. Cama, baú e bancada. Tratar com a Tonha, na Última Gota.', '(A porta é azul e o telhado tem um buraco do tamanho de uma mesa.)']);
    return;
  }
  const corpo = eu.corpo;
  escolhas(G.casa.dono ? 'Sua casa' : 'Sua casa (aluguel vence ' + diasEmPalavra(G.casa.ate - G.dia) + ')', [
    { txt: 'Dormir na cama', f: () => dormir(true, true) },
    { txt: 'Abrir o baú', f: () => abrePainel(ctxPainel, 'inventario', { nome: 'Baú da casa', grade: G.bau, bau: true }) },
    { txt: 'Usar a bancada (afiar as armas)', off: !armasGastas().length, porque: 'Nenhuma arma sua está gasta.', f: () => bancada('casa') },
    { txt: 'Sair', f: () => {} },
  ]);
  void corpo;
}
// as armas de corpo a corpo que já perderam fio: as duas mãos e as que estão na mochila
function armasGastas() {
  const c = eu.corpo, l = [c.eq.arma1, c.eq.arma2, ...c.grade.l.map(e => e.it)];
  return l.filter(it => it && ITENS[it.id].tipo === 'arma' && ITENS[it.id].classe !== 'arco' && (it.gasto || 0) >= 0.1);
}
function gastaFio(it) {
  if (!it || ITENS[it.id].classe === 'arco' || BIO.tem('graxa')) return;
  const antes = it.gasto || 0; it.gasto = Math.min(1, antes + 0.005 * (1 - tk('forja') * 0.01) * (sabe('forja', 1) ? 0.75 : 1) * (it.enc && it.enc.includes('ceu') ? 0.4 : 1));
  if (antes < 0.4 && it.gasto >= 0.4 && !G.avisou.fio) { G.avisou.fio = 1; aviso('A lâmina perdeu o fio e bate mais fraco. Uma bancada, ou o Bento, resolvem.', 4); }
  if (antes < 0.75 && it.gasto >= 0.75) aviso(nomeItem(it) + ' está cega.', 3);
}
// v57: a roupa que segura o golpe vai abrindo. Rasgada, protege quase a metade. A Dona Íris remenda.
function gastaRoupa(parte, dano, o = eu) {
  const it = o.corpo.eq[parte]; if (!it || !ITENS[it.id].def) return;
  const antes = it.gasto || 0; it.gasto = Math.min(1, antes + 0.012 + dano * 0.06);
  if (antes < 0.7 && it.gasto >= 0.7) aviso(nomeItem(it) + (o.nosso ? ' do ' + o.nome : '') + ' está em farrapos.', 3);
}
const nomeItem = it => { const n = ITENS[it.id].nome; return (/a$/.test(n.split(' ')[0]) ? 'A ' : 'O ') + n.toLowerCase(); };
// afiar: em casa gasta sucata (uma, ou duas se está cega); no Bento, cunhas
function bancada(onde) {
  const corpo = eu.corpo, l = armasGastas(), casa = onde === 'casa';
  const sucatasC = () => conta(corpo.grade, 'sucata') + conta(G.bau, 'sucata');
  const conserto = casa && raca().maquina && eu.vida < 0.95 && { txt: 'Consertar o próprio corpo (três sucatas)', off: sucatasC() < 3, porque: 'Falta sucata.', f: () => {   // v49: o Casco se conserta na bancada
    const daMochila = Math.min(3, conta(corpo.grade, 'sucata')); tira(corpo.grade, 'sucata', daMochila); tira(G.bau, 'sucata', 3 - daMochila);
    trabalhou(60); consertaCasco(0.8); aviso('Uma hora de chave e solda. A chapa fica torta, mas inteira.', 3);
  } };
  // v67: quem sabe de forja melhora a própria arma na bancada de casa
  const mao = corpo.eq.arma1, rar = mao && mao.rar || 0, acos = rar ? 4 : 2, temAco = () => conta(corpo.grade, 'aco') + conta(G.bau, 'aco');
  const bate = casa && mao && ITENS[mao.id].tipo === 'arma' && !ITENS[mao.id].ferramenta && !mao.lend && ITENS[mao.id].classe !== 'arco' && (rar === 0 && sabe('forja', 2) || rar === 1 && sabe('forja', 3)) && { txt: 'Bater aço na arma da mão (' + (rar ? 'quatro' : 'dois') + ' aços)', off: temAco() < acos, porque: 'Falta aço.', f: () => {
    const daMochila = Math.min(acos, conta(corpo.grade, 'aco')); tira(corpo.grade, 'aco', daMochila); tira(G.bau, 'aco', acos - daMochila);
    mao.rar = rar + 1; mao.gasto = 0; if (mao.rar === 2 && !mao.ef) { const efs = EFS_SORTE; mao.ef = efs[R() * efs.length | 0]; }
    trabalhou(rar ? 180 : 120); treina('forja', 0.8); som.forja(); G.flash = 0.25; aviso(rar ? 'O ferro canta diferente na última batida. Saiu ' + nomeIt(mao).toLowerCase() + '.' : 'Mais fio, mais peso no lugar certo. E foi você que fez.', 3.5);
  } };
  const encaixe = casa && SOLO.opEncaixe(null, () => bancada(onde));
  if (!l.length && (conserto || bate || encaixe)) { escolhas('Bancada', [bate, encaixe, conserto, { txt: 'Pronto', f: () => {} }].filter(Boolean)); return; }
  if (!l.length) { abreFala(casa ? 'Bancada' : 'Ferreiro Bento', [casa ? 'Suas armas estão com o fio bom.' : 'Essas aí ainda cortam. Volta quando estiverem cegas.']); return; }
  const custo = it => casa ? (it.gasto >= 0.75 && !sabe('forja', 1) ? 2 : 1) : Math.round(clamp(ITENS[it.id].val * (it.gasto >= 0.75 ? 0.16 : 0.09), 3, 18));
  const sucatas = () => conta(corpo.grade, 'sucata') + conta(G.bau, 'sucata');   // em casa, a sucata do baú também serve
  const pode = it => casa ? sucatas() >= custo(it) : corpo.cunhas >= custo(it);
  escolhas(casa ? 'Bancada' : 'Ferreiro Bento', [
    ...(bate ? [bate] : []), ...(encaixe ? [encaixe] : []), ...(conserto ? [conserto] : []),
    ...l.map(it => ({ txt: 'Afiar ' + ITENS[it.id].nome.toLowerCase() + ' (' + fioDe(it) + ', ' + custo(it) + (casa ? (custo(it) > 1 ? ' sucatas' : ' sucata') : ' cunhas') + ')', off: !pode(it), porque: casa ? 'Falta sucata.' : 'Faltam cunhas.', f: () => {
      if (casa) { const k = custo(it), daMochila = Math.min(k, conta(corpo.grade, 'sucata')); tira(corpo.grade, 'sucata', daMochila); tira(G.bau, 'sucata', k - daMochila); } else corpo.cunhas -= custo(it);
      if (casa) treina('forja', 0.15 + 0.35 * it.gasto);
      it.gasto = 0; som.em(eu.x).acerto(0.5, false); trabalhou(casa ? 20 : 10);
      aviso(casa && !eu.sub ? 'Pedra no fio, devagar. Afiada de novo.' : casa ? 'Pedra no fio, devagar, como o falecido da Tonha fazia. Afiada de novo.' : '"Pronto. Corta até pensamento."', 3);
      setTimeout(() => { if (!G.fala && !G.menu && armasGastas().length) bancada(onde); }, 50);
    } })),
    { txt: 'Pronto', f: () => {} },
  ]);
}
// v61: o que ficou de cada conversa, do jeito que se lembra (nada de ordem). feita: vira lembrança do dia em que se resolveu
function recordacoes() {
  const q = G.q, l = [], t = (k, feita, txt) => l.push({ k, feita: !!feita, txt }), corpo = eu.corpo;
  if (q.cantil) t('cantil', q.cantil === 2, q.cantil === 2 ? 'Troquei cinco pedaços de sucata com a Zuleica por um cantil. Agora eu carrego a água, e não o contrário.' : 'A Zuleica falou que troca um cantil por cinco pedaços de sucata. Disse que os montes brilham de longe.');
  if (q.ferr) t('ferr', q.ferr === 2, q.ferr === 2 ? 'A Zuleica teve a caixa de ferramentas de volta, inteira. Ganhei o lampião dela.' : tem(corpo, 'ferramentas') ? 'A caixa vermelha está comigo. É da Zuleica.' : 'Os bandidos do leste levaram a caixa de ferramentas da Zuleica. Vermelha, ela disse.');
  if (q.eng) t('eng', q.eng === 2, q.eng === 2 ? 'A bomba da cisterna voltou a girar. A Dona Celeste me deixa dormir na esteira de graça.' : 'A bomba da Dona Celeste parou por causa de uma engrenagem. Ela acha que ainda existe uma boa em algum monte de ferro velho.');
  if (q.casa) t(q.casa === 2 ? 'casa' : 'aluguel', q.casa === 2, q.casa === 2 ? 'Consertei o telhado com a Tonha. A casa da porta azul é minha. Nunca escrevi isso antes: minha.' : temCasa() ? 'A casa da porta azul é da Tonha, e o aluguel vence ' + diasEmPalavra(G.casa.ate - G.dia) + '. Ela falou em doze sucatas, seis lenhas e sessenta cunhas para ser minha de vez.' : 'O aluguel da casa da porta azul venceu. A Tonha guarda a chave.');
  if (q.joca && joca.preso) t('jocaPreso', false, 'O Sarko foi pego de novo pelo bando.');
  for (let i = 0; i < Math.min(q.procurado || 0, PROCURADOS.length); i++) {
    const P = PROCURADOS[i], feito = i < G.presos;
    t('proc' + i, feito, feito ? 'Entreguei o ' + P.nome + ' à Ferrugem. Pesava mais do que o cartaz dizia.' : 'Um cartaz no mural da Ferrugem: ' + P.nome + '. Dizem que ' + P.onde + '. Pagam por ele vivo.');
  }
  if (q.chefe) t('chefe', q.chefe === 3, q.chefe === 3 ? (G.lendas.brasaViva === 2 ? 'O Brasa morreu na mão dos guardas. O Mestre Ruço pegou a maça de volta.' : 'O Mestre Ruço pagou pelo Brasa e não perguntou como foi.') : q.chefe === 2 ? 'O Brasa caiu. O Mestre Ruço ainda não sabe.' : 'O Mestre Ruço perde o sono por causa do Brasa, que manda no acampamento do leste.');
  if (q.ancora) t('ancora', q.ancora >= 5, q.ancora === 5 ? 'Entreguei a meia âncora ao Mestre Ruço. O Senhor da Ferrugem tem o selo inteiro agora. Não sei se fiz bem.' : q.ancora === 6 ? 'A meia âncora ficou debaixo do balcão da Tonha. Só nós dois sabemos.' :
    q.ancora === 4 ? (tem(corpo, 'meiaAncora') ? 'A meia âncora do Reino está na minha mochila. O Mestre Ruço pagaria por ela. A Tonha esconderia. O Dimas sabe o que ela vale.' : 'Tive a meia âncora na mão. Não está mais comigo.') :
    q.ancora >= 2 ? 'A Joana viu o último trem passar, quando era menina: ia para a Estação Velha. O chefe da estação fugiu com a chave do cofre para o oásis do sul. Nos túneis, hoje, moram as Correntes.' + (q.chave ? ' A chave está comigo.' : '') :
    'O Dimas contou, baixinho, que a outra metade do selo do Reino sumiu com o último trem. E que a gente da Vila do Trilho sabe onde ele parou.');
  if (q.escamados) t('escamados', q.escamados === 2, q.escamados === 2 ? 'Abri as jaulas dos túneis. O Sesh e o Varo voltaram para a Vila do Trilho andando devagar, olhando para cima.' : q.capataz >= 2 ? 'A chave das jaulas está comigo. O Sesh e o Varo ainda estão lá embaixo.' : 'As Correntes levaram o Sesh e o Varo para os túneis da Estação Velha. O Capataz anda com a chave no cinto.');
  for (const Q of QUADRO) if (qd(Q.id)) t('quadro_' + Q.id, qd(Q.id) >= 3, qd(Q.id) >= 3 ? 'O Quadro pagou ' + (Q.ela ? 'pela ' : 'pelo ') + Q.nome + '. Riscaram o rosto ' + (Q.ela ? 'dela' : 'dele') + ' com carvão.' : qd(Q.id) === 2 ? 'Carrego a prova ' + (Q.ela ? 'da ' : 'do ') + Q.nome + '. O Quadro do Ponto Final paga por ela.' : 'O rosto ' + (Q.ela ? 'da ' : 'do ') + Q.nome + ' está no Quadro do Ponto Final. Dizem que ' + Q.onde + '.');
  for (const c of G.contratos.aceitos) t('contrato', false, 'Dei minha palavra no mural: ' + textoContrato(c)[0].toLowerCase() + textoContrato(c).slice(1) + '.' + (c.tipo === 'caca' && c.feitos >= c.q ? ' Está feito.' : '') + ' Paga ' + c.paga + ' cunhas.');
  return l;
}
// o boneco no menu: com a roupa, a arma na mão em guarda e girando
function desenhaRetrato(c, dir, o = eu) {
  const rg = c.getContext('2d'); rg.imageSmoothingEnabled = false;
  if (c.width !== 600) { c.width = 600; c.height = 520; }   // o dobro dos pixels do desenho
  rg.setTransform(2, 0, 0, 2, 0, 0); rg.imageSmoothingEnabled = false; rg.clearRect(0, 0, 300, 260);
  const F = FOLHA[o.folha], id = armaId(o.corpo), A2 = id && ARMA_IMG[id], t = FER.tipo(o), dor = t && FER.temFolha(o, t) ? t + '0' : null;   // machucado, o boneco mostra onde
  const q = A2 ? (A2.col.bloqueio !== undefined && !dor ? 'bloqueio' : A2.col.parado !== undefined ? 'parado' : Object.keys(A2.col)[0]) : 'parado', qc = dor && (!A2 || q === 'parado') ? dor : q, col = F.col[q];
  rg.fillStyle = 'rgba(96,52,30,.3)'; rg.beginPath(); rg.ellipse(150, 222, 34, 9, 0, 0, 6.283); rg.fill();
  const D = desenhoDe(o, qc, dir), mao = D && qc !== q ? D.anc.mao : [0, 0];
  if (D) ARTE.desenha(rg, D.A, D.k, 150, 222);
  else if (!HEROI.vindo(o === eu ? corpoEu() : o.camada || o.folha)) { const v = quadroComRoupa(o.folha, trocasDaRoupa(o.corpo), col, dir); rg.drawImage(v.img, v.x, v.y, F.fw, F.fh, 150 - F.ox, 222 - F.oy, F.fw, F.fh); }
  const virado = D && D.A.vira, dw = virado ? (8 - dir) % 8 : dir; if (virado) { rg.save(); rg.translate(300, 0); rg.scale(-1, 1); }
  if (A2) poePeca(rg, id, q, dw, 150 + mao[0], 222 + mao[1]);
  desenhaExtras(rg, o.corpo, qc, dw, 150, 222, !!A2, D && D.A, D && D.anc); if (virado) rg.restore();
  return !!D && (!t || !!dor);   // false: o desenho ainda está chegando, e o painel pinta de novo
}
// ---------- o mapa (aba Mapa): pergaminho, névoa macia no que não foi visto, ícone em cada lugar achado ----------
// tipo de cada lugar: a cor do medalhão e o desenho dentro
const MAPA_TIPO = { poco: ['agua', 'poco'], cisterna: ['agua', 'gota'], oasis: ['agua', 'palma'], onibus: ['gente', 'onibus'], cidade: ['gente', 'muralha'],
  vila: ['gente', 'casa'], acampamento: ['perigo', 'caveira'], ossada: ['perigo', 'ossos'], tuneis: ['perigo', 'arco'], ferrugem: ['gente', 'torre'],
  pedreira: ['trabalho', 'picareta'], salina: ['trabalho', 'cristal'], estacao: ['trabalho', 'roda'], guilda: ['gente', 'roda'], naves: ['perigo', 'ossos'], fendas: ['gente', 'casa'], raspagem: ['perigo', 'picareta'],
  forte: ['gente', 'muralha'], ferrovelho: ['trabalho', 'roda'], forja: ['trabalho', 'roda'], queimada: ['perigo', 'ossos'], farol: ['trabalho', 'torre'], minafunda: ['perigo', 'picareta'], ninho: ['perigo', 'caveira'], passagem: ['trabalho', 'arco'], covil: ['perigo', 'caveira'],
  arca: ['gente', 'muralha'], almirante: ['perigo', 'ossos'], torre: ['perigo', 'torre'], mosteiro: ['gente', 'arco'], maquinas: ['trabalho', 'roda'], engolida: ['perigo', 'muralha'], lago: ['agua', 'gota'], trepadeira: ['agua', 'palma'], perdida: ['perigo', 'ossos'], abandonado: ['trabalho', 'casa'], osso: ['perigo', 'ossos'] };
const MAPA_COR = { agua: '#2e6a86', gente: '#7a4a26', perigo: '#8e2c20', trabalho: '#5a5648' };
let PERGAMINHO = null, NEVOA = null;
function pergaminho() {   // a textura do papel, feita uma vez
  if (PERGAMINHO) return PERGAMINHO;
  const c = document.createElement('canvas'); c.width = c.height = 256; const p = c.getContext('2d');
  p.fillStyle = '#d9c597'; p.fillRect(0, 0, 256, 256);
  let sd = 7; const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 2600; i++) { const v = rr(); p.fillStyle = v < 0.5 ? 'rgba(120,88,48,' + (0.05 + rr() * 0.08) + ')' : 'rgba(255,244,214,' + (0.05 + rr() * 0.1) + ')'; p.fillRect(rr() * 256 | 0, rr() * 256 | 0, 1 + (rr() * 3 | 0), 1 + (rr() * 2 | 0)); }
  for (let i = 0; i < 30; i++) { p.strokeStyle = 'rgba(110,80,44,.06)'; p.beginPath(); const y = rr() * 256; p.moveTo(0, y); p.bezierCurveTo(80, y + rr() * 20 - 10, 170, y + rr() * 20 - 10, 256, y); p.stroke(); }
  return (PERGAMINHO = c);
}
function iconeMapa(mg, tipo, x, y, r) {
  const [cat, des] = DON.mapa(tipo) || MAPA_TIPO[tipo] || ['gente', 'casa'];
  mg.fillStyle = 'rgba(40,24,10,.35)'; mg.beginPath(); mg.arc(x + 1.5, y + 2, r + 2, 0, 6.283); mg.fill();
  mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.arc(x, y, r + 2, 0, 6.283); mg.fill();
  mg.fillStyle = '#e8d6a8'; mg.beginPath(); mg.arc(x, y, r + 0.8, 0, 6.283); mg.fill();
  mg.fillStyle = MAPA_COR[cat]; mg.beginPath(); mg.arc(x, y, r - 0.6, 0, 6.283); mg.fill();
  const k = r / 9; mg.save(); mg.translate(x, y); mg.scale(k, k);
  mg.fillStyle = mg.strokeStyle = '#f4e8c8'; mg.lineWidth = 1.6; mg.lineCap = 'round'; mg.lineJoin = 'round';
  const R = (a, b, w, h) => mg.fillRect(a, b, w, h), L = (...p) => { mg.beginPath(); mg.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) mg.lineTo(p[i], p[i + 1]); mg.stroke(); };
  const C = (a, b, rr, f = true) => { mg.beginPath(); mg.arc(a, b, rr, 0, 6.283); f ? mg.fill() : mg.stroke(); };
  if (des === 'poco') { mg.strokeRect(-4.5, -1, 9, 5); L(-5, -1, 0, -5, 5, -1); L(0, -5, 0, 1); }
  else if (des === 'gota') { mg.beginPath(); mg.moveTo(0, -6); mg.quadraticCurveTo(5, 1, 0, 5); mg.quadraticCurveTo(-5, 1, 0, -6); mg.fill(); }
  else if (des === 'palma') { L(0, 6, 0.5, -2); L(0.5, -2, -5, -1); L(0.5, -2, 5, -1); L(0.5, -2, -3, -5); L(0.5, -2, 4, -5); }
  else if (des === 'onibus') { R(-6, -3, 12, 6); mg.fillStyle = MAPA_COR.gente; R(-4.5, -2, 2.5, 2); R(-1, -2, 2.5, 2); R(2.5, -2, 2.5, 2); mg.fillStyle = '#f4e8c8'; C(-3.5, 4, 1.4); C(3.5, 4, 1.4); }
  else if (des === 'muralha') { R(-6, -1, 12, 6); R(-6, -4, 2.5, 3); R(-1.2, -4, 2.5, 3); R(3.5, -4, 2.5, 3); mg.fillStyle = MAPA_COR.gente; R(-1.3, 1.5, 2.6, 3.5); }
  else if (des === 'casa') { mg.beginPath(); mg.moveTo(-6, 0); mg.lineTo(0, -6); mg.lineTo(6, 0); mg.fill(); R(-4.5, 0, 9, 5.5); mg.fillStyle = MAPA_COR.gente; R(-1, 2, 2.2, 3.5); }
  else if (des === 'caveira') { C(0, -1.5, 4.6); R(-2.6, 2, 5.2, 3); mg.fillStyle = MAPA_COR.perigo; C(-1.8, -1.6, 1.2); C(1.8, -1.6, 1.2); R(-0.4, 2.2, 0.8, 2.4); }
  else if (des === 'ossos') { mg.lineWidth = 2.2; L(-5, -5, 5, 5); L(5, -5, -5, 5); C(-5, -5, 1.6); C(5, 5, 1.6); C(5, -5, 1.6); C(-5, 5, 1.6); }
  else if (des === 'arco') { mg.lineWidth = 2.2; mg.beginPath(); mg.arc(0, 1, 4.5, Math.PI, 0); mg.stroke(); L(-4.5, 1, -4.5, 5.5); L(4.5, 1, 4.5, 5.5); L(-6.5, 5.5, 6.5, 5.5); }
  else if (des === 'torre') { R(-2.5, -3, 5, 9); R(-4, -6, 8, 3); mg.fillStyle = MAPA_COR.gente; R(-1, -1, 2, 2); }
  else if (des === 'picareta') { mg.lineWidth = 2; L(-4, 5, 3, -2); mg.beginPath(); mg.moveTo(-3, -5); mg.quadraticCurveTo(3, -6, 6, 0); mg.stroke(); }
  else if (des === 'cristal') { mg.beginPath(); mg.moveTo(-4, 5); mg.lineTo(-3, -2); mg.lineTo(-1, 5); mg.fill(); mg.beginPath(); mg.moveTo(-1, 5); mg.lineTo(1, -6); mg.lineTo(3, 5); mg.fill(); mg.beginPath(); mg.moveTo(3, 5); mg.lineTo(4.5, 0); mg.lineTo(6, 5); mg.fill(); }
  else if (des === 'roda') { mg.lineWidth = 1.8; C(0, 0, 5, false); C(0, 0, 1.4); L(-5, 0, 5, 0); L(0, -5, 0, 5); L(-3.5, -3.5, 3.5, 3.5); L(3.5, -3.5, -3.5, 3.5); }
  mg.restore();
}
// os lugares de dentro do Ponto Final: aparecem com o mapa mais perto
const MAPA_CIDADE = { placa_armas: 'Forja do Bento', placa_utilidades: 'Seu Lauro', placa_roupas: 'Dona Íris', placa_bar: 'Bar A Última Gota', placa_casa: 'Casa da porta azul' };
// nome no mapa, sem cobrir outro nome: tenta em cima, embaixo e dos lados (ocupados: os retângulos já usados)
function rotuloLivre(mg, txt, x, y, r, tam, ocupados, opcional = false) {
  mg.font = '600 ' + tam + 'px "Cinzel", serif';
  const w = mg.measureText(txt).width + 6, h = tam + 4;
  const tenta = [[x, y - r - 6], [x, y + r + tam + 4], [x + r + 4 + w / 2, y + tam / 2 - 1], [x - r - 4 - w / 2, y + tam / 2 - 1], [x + r + 2 + w / 2, y - r - 2], [x - r - 2 - w / 2, y - r - 2], [x + r + 2 + w / 2, y + r + tam + 2], [x - r - 2 - w / 2, y + r + tam + 2]];
  for (const [tx, ty] of tenta) {
    const q = [tx - w / 2, ty - tam, w, h];
    if (q[0] < 14 || q[1] < 14 || q[0] + w > mg.canvas.width - 14 || q[1] + h > mg.canvas.height - 14) continue;   // nome cortado pela moldura não serve
    if (!ocupados.some(o => q[0] < o[0] + o[2] && o[0] < q[0] + q[2] && q[1] < o[1] + o[3] && o[1] < q[1] + q[3])) { ocupados.push(q); rotuloMapa(mg, txt, tx, ty, tam); return; }
  }
  if (opcional) return;   // sem lugar livre: um nome menor some, em vez de cobrir outro
  // um nome que precisa aparecer vai para o lado que cobre menos
  const cobre = q => ocupados.reduce((s, o) => s + Math.max(0, Math.min(q[0] + q[2], o[0] + o[2]) - Math.max(q[0], o[0])) * Math.max(0, Math.min(q[1] + q[3], o[1] + o[3]) - Math.max(q[1], o[1])), 0);
  let melhor = tenta[0], menos = Infinity;
  for (const t of tenta) { const c = cobre([t[0] - w / 2, t[1] - tam, w, h]); if (c < menos) { menos = c; melhor = t; } }
  melhor = [clamp(melhor[0], 14 + w / 2, mg.canvas.width - 14 - w / 2), clamp(melhor[1], 14 + tam, mg.canvas.height - 18)];
  ocupados.push([melhor[0] - w / 2, melhor[1] - tam, w, h]); rotuloMapa(mg, txt, melhor[0], melhor[1], tam);
}
// uma nota à mão, em poucas linhas, num papelzinho: vai para o lado que estiver livre (ou não aparece)
function notaMapa(mg, linhas, x, y, tam, ocupados, sinais = []) {
  if (!linhas.length) return true;
  mg.font = 'italic 600 ' + tam + 'px "Cinzel", serif'; const w = Math.max(...linhas.map(l => mg.measureText(l).width)) + 14, h = linhas.length * (tam + 3) + 8;
  for (const [tx, ty] of [[x - w / 2, y + 12], [x + 16, y - h / 2], [x - w - 16, y - h / 2], [x - w / 2, y - h - 14], [x + 14, y + 14], [x - w - 14, y + 14], [x - w / 2, y + 40], [x + 40, y - h - 30], [x - w - 40, y - h - 30]]) {
    if (tx < 14 || ty < 14 || tx + w > mg.canvas.width - 14 || ty + h > mg.canvas.height - 14 || [ocupados, sinais].some(l => l.some(o => tx < o[0] + o[2] && o[0] < tx + w && ty < o[1] + o[3] && o[1] < ty + h))) continue;
    ocupados.push([tx, ty, w, h]); mg.fillStyle = 'rgba(240,226,188,.86)'; mg.fillRect(tx, ty, w, h); mg.strokeStyle = 'rgba(90,56,24,.45)'; mg.lineWidth = 1; mg.strokeRect(tx + 0.5, ty + 0.5, w - 1, h - 1);
    mg.textAlign = 'left'; mg.textBaseline = 'alphabetic'; mg.fillStyle = '#5a2a18'; linhas.forEach((l, i) => mg.fillText(l, tx + 7, ty + 3 + (i + 1) * (tam + 3) - 3)); return true;
  }
}
function rotuloMapa(mg, txt, x, y, tam) {
  mg.font = '600 ' + tam + 'px "Cinzel", serif'; mg.textAlign = 'center'; mg.textBaseline = 'alphabetic';
  mg.lineWidth = 3.2; mg.strokeStyle = 'rgba(236,220,180,.92)'; mg.lineJoin = 'round'; mg.strokeText(txt, x, y);
  mg.fillStyle = '#2a1a0e'; mg.fillText(txt, x, y);
}
function rosaDosVentos(mg, x, y, r) {
  mg.save(); mg.translate(x, y);
  mg.fillStyle = 'rgba(42,26,14,.18)'; mg.beginPath(); mg.arc(0, 0, r * 0.62, 0, 6.283); mg.fill();
  for (let i = 0; i < 8; i++) {
    const a = i * Math.PI / 4, l = i % 2 ? r * 0.5 : r, w = i % 2 ? r * 0.1 : r * 0.16;
    mg.save(); mg.rotate(a);
    mg.fillStyle = '#3a2412'; mg.beginPath(); mg.moveTo(0, -l); mg.lineTo(w, 0); mg.lineTo(0, 0); mg.fill();
    mg.fillStyle = '#b89a62'; mg.beginPath(); mg.moveTo(0, -l); mg.lineTo(-w, 0); mg.lineTo(0, 0); mg.fill();
    mg.restore();
  }
  rotuloMapa(mg, 'N', 0, -r - 4, 12);
  mg.restore();
}
// v74: o que o vendedor desenhou na beira do caminho. p: caveira (cobram passagem); b: pegada; v: redemoinho
function sinalMapa(mg, t, x, y) {
  if (x < 12 || y < 12 || x > mg.canvas.width - 12 || y > mg.canvas.height - 12) return;
  mg.save(); mg.translate(x + 11, y - 11); mg.fillStyle = 'rgba(240,226,190,.94)'; mg.strokeStyle = '#3a2412'; mg.lineWidth = 1.3; mg.beginPath(); mg.arc(0, 0, 9.5, 0, 6.283); mg.fill(); mg.stroke(); mg.fillStyle = '#3a1a10';
  if (t === 'p') { mg.beginPath(); mg.arc(0, -1.6, 5, 0, 6.283); mg.fill(); mg.fillRect(-2.8, 1.6, 5.6, 4); mg.fillStyle = '#f0e2be'; mg.beginPath(); mg.arc(-2, -1.4, 1.5, 0, 6.283); mg.arc(2, -1.4, 1.5, 0, 6.283); mg.fill(); mg.fillRect(-1.2, 3, 0.8, 2.6); mg.fillRect(0.6, 3, 0.8, 2.6); }
  else if (t === 'b') { mg.beginPath(); mg.ellipse(0, 2.4, 3.6, 2.9, 0, 0, 6.283); mg.fill(); for (const [a, b] of [[-4.3, -0.8], [-1.6, -3.8], [1.6, -3.8], [4.3, -0.8]]) { mg.beginPath(); mg.ellipse(a, b, 1.35, 1.9, a * 0.09, 0, 6.283); mg.fill(); } }
  else { mg.strokeStyle = '#2e5a6e'; mg.lineWidth = 1.7; mg.beginPath(); for (let i = 0; i <= 44; i++) { const a = i / 44 * 13.2, q = 0.6 + i / 44 * 5.8; mg[i ? 'lineTo' : 'moveTo'](Math.cos(a) * q, Math.sin(a) * q * 0.82); } mg.stroke(); }
  mg.restore();
}
// v73: os biomas e as estradas que você comprou no papel, por cima do que ainda não foi visto
function desenhaCartas(mg, k, cx, cy, W, H) {
  mg.save(); mg.lineCap = 'round'; mg.lineJoin = 'round';
  for (const r of CART.regioes()) {
    const x = r.x * k - cx, y = r.y * k - cy, a = r.rx * k, b = r.ry * k; if (x + a < 0 || y + b < 0 || x - a > W || y - b > H) continue;
    const cor = r.t ? r.t[2] : r.id === 'sal' ? [250, 246, 236] : [214, 150, 80];
    mg.beginPath(); for (let i = 0; i <= 72; i++) { const u = i / 72 * 6.2832, d = 1 + Math.sin(u * 5 + r.x) * 0.018 + Math.sin(u * 11 + r.y) * 0.012; mg[i ? 'lineTo' : 'moveTo'](x + Math.cos(u) * a * d, y + Math.sin(u) * b * d); }
    mg.fillStyle = `rgba(${cor.join(',')},${r.id === 'vazio' ? 0.16 : 0.34})`; mg.fill(); mg.strokeStyle = 'rgba(74,44,20,.6)'; mg.lineWidth = 1.4; mg.setLineDash([7, 4]); mg.stroke(); mg.setLineDash([]);
  }
  for (const r of CART.rotas()) {
    for (const l of r.linhas) { mg.beginPath(); l.forEach(([x, y], i) => mg[i ? 'lineTo' : 'moveTo'](x * k - cx, y * k - cy)); mg.strokeStyle = 'rgba(240,226,190,.75)'; mg.lineWidth = 4.4; mg.stroke(); mg.strokeStyle = '#94301e'; mg.lineWidth = 2; mg.setLineDash([7, 5]); mg.stroke(); mg.setLineDash([]); }
    if (r.v.horas >= 3) { mg.beginPath(); r.v.seco.pts.forEach(([x, y], i) => mg[i ? 'lineTo' : 'moveTo'](x * k - cx, y * k - cy)); mg.strokeStyle = 'rgba(214,150,40,.55)'; mg.lineWidth = 7; mg.stroke(); }   // v74: o trecho mais comprido sem água
    for (const t of r.sabe) for (const o of r.v[t]) sinalMapa(mg, t, o.x * k - cx, o.y * k - cy);
    for (const [x0, y0] of r.agua) { const x = x0 * k - cx, y = y0 * k - cy; mg.fillStyle = '#f0e2be'; mg.beginPath(); mg.arc(x, y, 5.4, 0, 6.283); mg.fill(); mg.fillStyle = '#2e6a86'; mg.beginPath(); mg.moveTo(x, y - 4.4); mg.quadraticCurveTo(x + 4.4, y + 1, x, y + 3.8); mg.quadraticCurveTo(x - 4.4, y + 1, x, y - 4.4); mg.fill(); }
    for (const id of r.fim) { const l = LUGAR[id]; if (!l || vistoEm(l.x, l.y)) continue; const x = l.x * k - cx, y = l.y * k - cy; mg.fillStyle = '#e8d6a8'; mg.strokeStyle = '#2a1a0e'; mg.lineWidth = 2; mg.beginPath(); mg.arc(x, y, 4.5, 0, 6.283); mg.fill(); mg.stroke(); }
  }
  mg.restore();
}
function desenhaMapaEm(c, zoom = 1, centro = null) {   // centro: o ponto do mundo no meio do papel (sem ele, você)
  const EU = ondeNoMapa(), subMapa = eu.sub && !casaEm(eu.x, eu.y), F = folhaDoMapa(M, G, subMapa);
  const W = c.width, H = c.height, pad = 26, mg = c.getContext('2d'), k = Math.min((W - 2 * pad) / F.w, (H - 2 * pad) / F.h) * zoom;
  // longe: o mapa inteiro no meio do papel, com margem; perto: segue você
  const CE = centro || EU, ax = zoom > 1 ? clamp((CE.x - F.x0) * k - W / 2, -pad, F.w * k - W + pad) : (F.w * k - W) / 2, ay = zoom > 1 ? clamp((CE.y - F.y0) * k - H / 2, -pad, F.h * k - H + pad) : (F.h * k - H) / 2;
  const cx = ax + F.x0 * k, cy = ay + F.y0 * k;   // para achar no papel um ponto do mundo: x * k - cx
  mg.imageSmoothingEnabled = true;
  mg.fillStyle = mg.createPattern(pergaminho(), 'repeat'); mg.fillRect(0, 0, W, H);
  // o chão, puxado para a cor de tinta velha e misturado ao papel
  mg.globalAlpha = 0.82; mg.filter = 'sepia(.45) saturate(.8) contrast(1.08)';
  mg.drawImage(F.img, -ax, -ay, F.w * k, F.h * k);   // os túneis só aparecem lá embaixo
  mg.filter = 'none'; mg.globalAlpha = 1;
  // a névoa: o que nunca foi visto volta a ser papel em branco, com a borda macia
  if (!NEVOA) NEVOA = document.createElement('canvas');
  if (NEVOA.width !== F.gw) { NEVOA.width = F.gw; NEVOA.height = F.gh; }
  if (NEVOA.de !== F.visto || performance.now() - NEVOA.t > 900) {   // com a mira puxando o papel, a mesma névoa serve por um instante
    const nv = NEVOA.getContext('2d'), im = nv.createImageData(F.gw, F.gh);
    for (let i = 0; i < F.gw * F.gh; i++) { im.data[i * 4] = 217; im.data[i * 4 + 1] = 197; im.data[i * 4 + 2] = 151; im.data[i * 4 + 3] = F.visto[i] ? 0 : 255; }
    nv.putImageData(im, 0, 0);
    NEVOA.de = F.visto; NEVOA.t = performance.now();
  }
  mg.drawImage(NEVOA, -ax, -ay, F.w * k, F.h * k);
  mg.globalAlpha = 0.55; mg.fillStyle = mg.createPattern(pergaminho(), 'repeat');
  mg.globalCompositeOperation = 'source-atop'; mg.fillRect(0, 0, W, H); mg.globalCompositeOperation = 'source-over'; mg.globalAlpha = 1;
  if (!subMapa) desenhaCartas(mg, k, cx, cy, W, H);
  const visto = (x, y) => x >= F.x0 && y >= F.y0 && x < F.x0 + F.w && y < F.y0 + F.h && F.visto[Math.floor((y - F.y0) / CEL) * F.gw + Math.floor((x - F.x0) / CEL)];
  // veios já vistos (para planejar a mineração): ferro cor de ferrugem, cobre verde, sal branco; vazio fica oco
  for (const v of M.veios) {
    if (!visto(v.x, v.y)) continue;
    const vx = v.x * k - cx, vy = v.y * k - cy, cor = { ferro: '#8a3e24', cobre: '#3e8a6a', sal: '#f4f0e6', salRosa: '#e09a96', enxofre: '#d8b830', bronze: '#a87830', vidroRaio: '#7ab8c8', ferroCeu: '#2e2e38' }[v.min];
    mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.moveTo(vx, vy - 5); mg.lineTo(vx + 4.5, vy); mg.lineTo(vx, vy + 5); mg.lineTo(vx - 4.5, vy); mg.fill();
    mg.fillStyle = v.carga > 0 ? cor : '#a89878'; mg.beginPath(); mg.moveTo(vx, vy - 3.4); mg.lineTo(vx + 3, vy); mg.lineTo(vx, vy + 3.4); mg.lineTo(vx - 3, vy); mg.fill();
  }
  for (const a of G.achados || []) if (a.marcado) {   // o X do mapa de garimpeiro: um cofre enterrado
    const x = a.x * k - cx, y = a.y * k - cy;
    mg.lineCap = 'round'; mg.strokeStyle = '#2a1a0e'; mg.lineWidth = 4; mg.beginPath(); mg.moveTo(x - 5, y - 5); mg.lineTo(x + 5, y + 5); mg.moveTo(x + 5, y - 5); mg.lineTo(x - 5, y + 5); mg.stroke();
    mg.strokeStyle = '#b02a18'; mg.lineWidth = 2; mg.stroke(); mg.lineCap = 'butt';
  }
  // os lugares achados: medalhão com o desenho do tipo e o nome com fundo claro
  const r = 7 + Math.min(zoom, 4) * 1.2, ocupados = [];
  const lugares = Object.entries(LUGAR).filter(([id, l]) => visto(l.x, l.y) && !(id === 'tuneis' && !subMapa));
  for (const [, l] of lugares) { const x = l.x * k - cx, y = l.y * k - cy; ocupados.push([x - r - 2, y - r - 2, 2 * r + 4, 2 * r + 4]); }
  const naTela = lugares.filter(([, l]) => { const x = l.x * k - cx, y = l.y * k - cy; const m = r + 9; return x > m && y > m && x < W - m && y < H - m; });   // medalhão cortado pela moldura não entra
  for (const [id, l] of naTela) iconeMapa(mg, id, l.x * k - cx, l.y * k - cy, r);   // primeiro todos os medalhões, depois os nomes: um medalhão nunca cobre um nome
  // de longe, quem não tem lugar para o nome fica só com o medalhão: o nome aparece ao chegar mais perto. As cidades vêm antes.
  const ORDEM = ['cidade', 'onibus', 'vila', 'mosteiro', 'arca', 'forte', 'torre', 'vilapedra', 'fendas'], peso = id => (ORDEM.indexOf(id) + 1) || 99;
  for (const [id, l] of naTela.sort((a, b) => peso(a[0]) - peso(b[0]))) rotuloLivre(mg, l.nome, l.x * k - cx, l.y * k - cy, r, 11 + Math.min(zoom, 4), ocupados, zoom < 2 && peso(id) > 2);
  // os nomes dos biomas e de onde as estradas compradas terminam
  const pontas = new Set();
  if (!subMapa) {
    for (const l of CART.regioes()) { const x = l.x * k - cx, y = (l.y - (l.id === 'vazio' ? 0 : l.ry * 0.95)) * k - cy; if (x > 30 && y > 30 && x < W - 30 && y < H - 30) rotuloLivre(mg, l.nome, x, y, 4, 13 + Math.min(zoom, 6), ocupados); }
    for (const id of new Set(CART.rotas().flatMap(r => r.fim))) { const l = LUGAR[id]; pontas.add(l.nome); const x = l.x * k - cx, y = l.y * k - cy; if (!visto(l.x, l.y) && x > 14 && y > 14 && x < W - 14 && y < H - 14) rotuloLivre(mg, l.nome, x, y, 5, 11 + Math.min(zoom, 4), ocupados); }
  }
  if (zoom >= 8) for (const co of M.coisas) {   // perto: as lojas, o bar e a casa do Ponto Final
    const nome = MAPA_CIDADE[co.nome]; if (!nome || !visto(co.x, co.y)) continue;
    const x = co.x * k - cx, y = co.y * k - cy; if (x < -40 || y < -40 || x > W + 40 || y > H + 40) continue;
    mg.fillStyle = '#2a1a0e'; mg.fillRect(x - 4, y - 4, 8, 8); mg.fillStyle = co.nome === 'placa_casa' ? '#3c6ec0' : '#c8964e'; mg.fillRect(x - 2.5, y - 2.5, 5, 5);
    rotuloLivre(mg, nome, x, y, 4, zoom >= 16 ? 13 : 11, ocupados, zoom < 16);
  }
  if (!subMapa) {
    VAZ.mapa(mg, k, cx, cy, rotuloLivre, ocupados, zoom);
    // v74: a letra miúda dos mapas comprados: a viagem na margem da estrada e o que cada praça paga
    const sinais = CART.rotas().flatMap(r => [...r.sabe].flatMap(q => r.v[q]).map(o => [o.x * k - cx, o.y * k - cy - 22, 22, 22]));
    if (zoom >= 1.5) for (const r of CART.rotas()) {
      const l = r.linhas[0];
      for (const f of [0.42, 0.52, 0.32, 0.62, 0.22, 0.72]) {   // o primeiro trecho da estrada com papel livre ao lado
        const [x0, y0] = l[l.length * f | 0], x = x0 * k - cx, y = y0 * k - cy;
        if (x > 20 && y > 20 && x < W - 20 && y < H - 20 && notaMapa(mg, r.v.nota.split('. '), x, y, 11 + Math.min(zoom, 5) * 0.5, ocupados, sinais)) break;
      }
    }
    for (const q of CART.comercio()) {
      const x = q.x * k - cx, y = q.y * k - cy; if (x < 14 || y < 14 || x > W - 14 || y > H - 14) continue;
      if (zoom < 4) { mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.arc(x + r * 0.9, y - r * 0.9, 4.6, 0, 6.283); mg.fill(); mg.fillStyle = '#d8a63a'; mg.beginPath(); mg.arc(x + r * 0.9, y - r * 0.9, 3.2, 0, 6.283); mg.fill(); }
      if (!visto(q.x, q.y)) { mg.fillStyle = '#e8d6a8'; mg.strokeStyle = '#2a1a0e'; mg.lineWidth = 2; mg.beginPath(); mg.arc(x, y, 4.5, 0, 6.283); mg.fill(); mg.stroke(); if (!pontas.has(q.nome)) rotuloLivre(mg, q.nome, x, y, 5, 11 + Math.min(zoom, 4), ocupados, zoom < 2); }
      if (zoom >= 4) notaMapa(mg, [q.falta.length && 'Paga bem: ' + q.falta.join(', '), q.sobra.length && 'Barato: ' + q.sobra.join(', ')].filter(Boolean), x, y + r + 16, 12, ocupados, sinais);
    }
  }
  BAS.mapa(mg, k, cx, cy, rotuloMapa);
  if (!subMapa) for (const q of COMC.mapa()) { const x = q.x * k - cx, y = q.y * k - cy; if (x < 8 || y < 8 || x > W - 8 || y > H - 8) continue; mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.arc(x, y, 6, 0, 6.283); mg.fill(); mg.fillStyle = '#c87a3a'; mg.beginPath(); mg.arc(x, y, 4, 0, 6.283); mg.fill(); rotuloMapa(mg, q.nome, x, y + 16, 12); }
  // o Sarko e o Joca, quem estiver solto
  for (const joca of soltos()) {
    const jx = joca.x * k - cx, jy = joca.y * k - cy;
    mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.arc(jx, jy, 6, 0, 6.283); mg.fill();
    mg.fillStyle = '#d88a3a'; mg.beginPath(); mg.arc(jx, jy, 4.5, 0, 6.283); mg.fill();
    if (joca.modo === 'espera') rotuloMapa(mg, joca.nome, jx, jy - 9, 11);
  }
  if (CAO.dono) {   // o Biscoito
    const bx = CAO.x * k - cx, by = CAO.y * k - cy;
    mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.arc(bx, by, 4.5, 0, 6.283); mg.fill();
    mg.fillStyle = '#e0b070'; mg.beginPath(); mg.arc(bx, by, 3.2, 0, 6.283); mg.fill();
  }
  for (const f of CARGAS) if (f.dono) {   // v50: os bichos de carga (com o nome quando ficaram esperando ou para trás)
    const bx = f.x * k - cx, by = f.y * k - cy;
    mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.arc(bx, by, 5.5, 0, 6.283); mg.fill();
    mg.fillStyle = '#9ab86a'; mg.beginPath(); mg.arc(bx, by, 4, 0, 6.283); mg.fill();
    if (f.modo !== 'segue' || dist(f, eu) > 1200) rotuloMapa(mg, f.nome, bx, by + 18, 11);   // embaixo do ponto, para não cobrir o nome do lugar
  }
  MRC.desenha(mg, k, cx, cy, W, H, subMapa, zoom);   // o que você riscou
  // você: uma seta vermelha que aponta para onde olha
  const px = EU.x * k - cx, py = EU.y * k - cy, a = Math.atan2(Math.cos(eu.ang) / 1.6, Math.sin(eu.ang));
  mg.save(); mg.translate(px, py); mg.rotate(a);
  mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.moveTo(11, 0); mg.lineTo(-7, -7.5); mg.lineTo(-3, 0); mg.lineTo(-7, 7.5); mg.closePath(); mg.fill();
  mg.fillStyle = '#c0301c'; mg.beginPath(); mg.moveTo(8, 0); mg.lineTo(-5, -5.2); mg.lineTo(-2, 0); mg.lineTo(-5, 5.2); mg.closePath(); mg.fill();
  mg.restore();
  // moldura: vinheta, filete duplo e a rosa dos ventos
  const vg = mg.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.42, W / 2, H / 2, Math.max(W, H) * 0.72);
  vg.addColorStop(0, 'rgba(90,56,24,0)'); vg.addColorStop(1, 'rgba(90,56,24,.38)'); mg.fillStyle = vg; mg.fillRect(0, 0, W, H);
  mg.strokeStyle = '#3a2412'; mg.lineWidth = 2; mg.strokeRect(6, 6, W - 12, H - 12); mg.lineWidth = 1; mg.strokeRect(11, 11, W - 22, H - 22);
  rosaDosVentos(mg, W - 52, H - 58, 30);
  return { k, cx, cy, F, baixo: !!subMapa, EU };
}
const ctxPainel = {
  nasCostas: () => eu.carrega && { nome: eu.carrega.nome, kg: CAR.extra() },
  get corpo() { return eu.corpo; }, eu, aviso: t => aviso(t, 2), som: n => som[n] && som[n](),
  mudouRoupa: () => {}, esgotou: (k, id) => { (G.esgotou = G.esgotou || {})[k + ':' + id] = G.dia; }, largaChao: (id, q, it) => largaChao(id, q, it), fama: () => fama(), famaSimbolos: () => GRUPOS.map(g => urlSimbolo(g[2])), rep: () => GRUPOS.map(g => G.rep[g[0]]), raca: () => (eu.cara && eu.cara.nome ? { ...raca(), nome: eu.cara.nome + ', ' + raca().nome } : raca()), retrato: () => meuRetrato(), clima: () => ({ ...(G.clima || clima()), queima: G.queima || 0, descalco: !eu.corpo.eq.pes }), 
  companheiro: () => [CAO.dono ? 'Biscoito, ' + (CAO.caido ? 'caído' : estadoCao() || 'bem') : '', ...CARGAS.filter(f => f.dono).map(f => f.nome + ', ' + (f.caido ? 'caída' : estadoCarga(f) || 'bem') + (f.modo !== 'segue' ? ', esperando onde você deixou' : '')), ...soltos().map(joca => joca.nome + ', ' + (joca.caido ? 'desacordado' : joca.vida > 0.9 ? 'inteiro' : joca.vida > 0.5 ? 'machucado' : 'muito ferido') +
    (joca.modo === 'espera' ? ', esperando onde você deixou' : ', andando com você') + ' · ' + (joca.corpo.eq.arma1 ? nomeIt(joca.corpo.eq.arma1).toLowerCase() : 'de mãos vazias'))].filter(Boolean).join(' · '),
  serve: id => { const l = FOG.serve(id); return [...SAB.serve(id), ...(l.length ? [...l, (E.usaPad ? 'Segure ' : 'Tecla ') + tecla('B', 'Select') + ' para montar'] : l)]; }, usaItem: e => usaItem(e), diarioHTML: () => DES.html(), marcas: () => DES.marcas(), graves: () => Object.keys(G.dest.grave).map(k => (raca().maquina ? { cabeca: 'chapa da cabeça amassada', tronco: 'peito rachado', pernas: 'joelho fora do eixo', braco: 'ombro solto' } : { cabeca: 'corte fundo na cabeça', tronco: 'costela quebrada', braco: 'braço quebrado', pernas: 'perna em mau estado' })[k]).concat(MEMB.linhas(eu)), naoUsa: it => MEMB.naoUsa(eu, it), mundoHTML, mundoN: () => paginasAbertas().length, controlesHTML, desenhaRetrato, desenhaMapa: desenhaMapaEm, riscos: MRC,
  aoFechar: () => { if (G.cunhasLoja !== undefined) { treina('comercio', Math.abs(eu.corpo.cunhas - G.cunhasLoja) * 0.004); G.cunhasLoja = undefined; } },
  treino: () => HAB.lista(), treinoDeles: () => HAB.outros(),
  // o mesmo menu, visto por quem anda com você (só quem está solto; porque: agora não dá)
  deles: () => soltos().map(j => ({ quem: j.nosso, nome: j.nome, ctx: CTX_DELES[j.nosso], porque: j.caido ? 'O ' + j.nome + ' está desacordado.' : !j.J.perto() ? 'O ' + j.nome + ' está longe demais para mexer nas coisas dele.' : '' })),
};
const DESC_DELES = {
  joca: 'Escamado, fugido da fila de sal das Correntes. O sol quase não o seca, mas a noite fria pesa. Aprende fazendo, igual a você.',
  joca2: 'Carregador da Guilda, largado no Covil quando ninguém pagou o resgate. Aprende fazendo, igual a você.' };
const ctxDele = joca => { const ctxJoca = Object.create(ctxPainel, Object.getOwnPropertyDescriptors({
  get corpo() { return joca.corpo; }, eu: joca, nasCostas: () => null, clima: null, fama: null, rep: null, famaSimbolos: null, marcas: null, graves: () => MEMB.linhas(joca), companheiro: null, treinoDeles: null,
  raca: () => ({ nome: joca.nome, desc: DESC_DELES[joca.nosso] }), retrato: () => urlRetrato(joca.camada),
  desenhaRetrato: (c, dir) => desenhaRetrato(c, dir, joca), treino: () => HAB.lista(joca), mudouRoupa: () => HAB.mochila(joca),
  naoUsa: it => (ITENS[it.id].soEu ? 'O ' + joca.nome + ' não sabe usar isso.' : MEMB.naoUsa(joca, it)), usaItem: e => { const nao = joca.J.usa(e); if (nao) { som.nao(); aviso(nao, 2.6); } if (PN.aberto) desenhaPainel(); },
  estado: () => PRO.noMenu(joca) + (joca.modo === 'espera' ? 'Esperando onde você deixou.' : 'Andando com você.') + ' ' + TATICAS[joca.tatica || 'junto'][0] + '.',
  outra: { nome: 'Sua mochila', get grade() { return eu.corpo.grade; }, bau: true, minha: true, peso: () => pesoTotal(eu.corpo).toFixed(1).replace('.', ',') + ' / ' + cargaMax(eu.corpo) + ' kg', cheia: () => pesoTotal(eu.corpo) > cargaMax(eu.corpo) },
  pesoTxt: () => COM.conta(joca), pesado: () => COM.peso(joca) > COM.max(joca),
  abriu: () => { ctxJoca.armas = [joca.corpo.eq.arma1, joca.corpo.eq.arma2]; }, armas: null,
  fechou: () => { const e = joca.corpo.eq, a = ctxJoca.armas; if (a && (a[0] !== e.arma1 || a[1] !== e.arma2) && (e.arma1 || e.arma2)) joca.escolheu = true; arrumaJoca(joca); },
})); return ctxJoca; };
const CTX_DELES = Object.fromEntries(NOSSOS.map(j => [j.nosso, ctxDele(j)]));
function usaItem(e) {
  const corpo = eu.corpo, d = ITENS[e.it.id], maq = raca().maquina;
  const gasta = () => { e.it.q--; if (e.it.q <= 0) corpo.grade.l.splice(corpo.grade.l.indexOf(e), 1); };
  // no fim do gesto o item pode ter mudado de lugar na mochila (ou saído dela)
  const leva = (qual, faz) => { const id = e.it.id; if (!gesto(qual, () => { if (!corpo.grade.l.includes(e)) { e = corpo.grade.l.find(x => x.it.id === id); if (!e) return; } faz(); })) som.nao(); };
  if (maq && (d.tipo === 'comida' || d.tipo === 'cura' || d.tipo === 'remedio' || d.tipo === 'tala')) { som.nao(); aviso(d.tipo === 'comida' ? 'Você não come. Um Casco vive de óleo.' : 'Pano não segura chapa. Um Casco se conserta com kit de reparo, numa bancada ou com quem entende.', 3); return; }
  if (e.it.id === 'odre') {
    if (corpo.agua <= 0) { som.nao(); aviso('O odre está vazio.', 2); return; }
    if (!gesto('bebe', () => { if (corpo.agua > 0) { corpo.agua--; eu.need.sede = Math.max(0, eu.need.sede - 0.35); } })) som.nao();
    return;
  }
  if (d.tipo === 'oleo') {
    if (!maq) { if (MEMB.oleo(eu)) { gasta(); if (PN.aberto) desenhaPainel(); return; } som.nao(); aviso('É óleo de máquina. Não se bebe: é para os Cascos, e para junta de ferro.', 2.5); return; }
    leva('come', () => { eu.need.fome = Math.max(0, eu.need.fome - 0.6); MEMB.oleo(eu); gasta(); som.bebe(); aviso('O óleo desce pelas juntas. Tudo range menos.', 2.5); });
  } else if (d.tipo === 'reparo') {
    if (!maq) { som.nao(); aviso('É para consertar Casco. Em gente de carne não serve.', 2.5); return; }
    if (eu.vida > 0.97 && eu.ferida[FER.pior(eu)] <= 0.1) { som.nao(); aviso('Nada solto para apertar.', 2); return; }
    if (conta(corpo.grade, 'sucata') < 1) { som.nao(); aviso('Precisa de um pedaço de sucata para remendar a chapa.', 2.5); return; }
    tira(corpo.grade, 'sucata', 1); gasta(); treina('cura', 0.35); consertaCasco(0.4 + tk('cura') * 0.008); aviso('Rebite, arame e um pedaço de chapa. Segura.', 2.5);
  } else if (d.tipo === 'pecaCasco') {
    if (!maq) { som.nao(); aviso(MEMB.nivel(eu, d.parte) ? 'Serve em você, mas não sozinho: a Odete, o Mestre Tenaz ou o Mestre Ruço instalam.' : 'Só serve num Casco. Para você, vale como sucata cara.', 3); return; }
    if (MEMB.nivel(eu, d.parte) === 'coto') { som.nao(); aviso('Para encaixar falta um kit de reparo: está no menu Construir.', 3); return; }
    G.pecasCasco = G.pecasCasco || {};
    if (G.pecasCasco[d.parte]) { som.nao(); aviso('Você já trocou essa peça.', 2); return; }
    G.pecasCasco[d.parte] = true; gasta(); som.achou(); G.flash = 0.2;
    aviso(d.parte === 'braco' ? 'Você desparafusa o braço velho e encaixa o novo. O pistão estala: bate mais forte agora.' : 'Perna nova, de mola dura. O passo fica mais ligeiro.', 4);
  } else if (d.tipo === 'agua') {
    if (maq) { if (corpo.agua <= 0) { som.nao(); aviso('O cantil está vazio.', 2); return; } leva('bebe', () => { if (corpo.agua <= 0) return; corpo.agua--; eu.need.sede = Math.max(0, eu.need.sede - 0.35); aviso('Você joga água na chapa. Ela chia e esfria.', 2); }); return; }
    if (corpo.agua <= 0) { som.nao(); aviso('O cantil está vazio.', 2); return; }
    leva('bebe', () => { if (corpo.agua <= 0) return; corpo.agua--; eu.need.sede = Math.max(0, eu.need.sede - 0.35); });
  } else if (d.tipo === 'comida') {
    leva('come', () => { eu.need.fome = Math.max(0, eu.need.fome - d.fome * HAB.mataFome(e.it.id)); HAB.comeu(e.it.id); BIO.comeu(e.it.id); eu.need.sede = clamp(eu.need.sede + (d.sede || 0), 0, 1);
    if (d.cru && R() < 0.35) { eu.need.sede = clamp(eu.need.sede + 0.15, 0, 1); eu.fol = Math.max(0, eu.fol - 0.3); aviso('A carne crua revira a barriga. Dá uma sede danada.', 3); }
    gasta(); });
  } else if (d.tipo === 'cura') {
    if (eu.sangra < 0.03 && eu.vida > 0.97) { som.nao(); aviso('Nenhum corte para enfaixar.', 2); return; }
    if (PN.aberto) fechaPainel();
    eu.estado = 'enfaixa'; eu.acao = { t: 0, dur: 1.6 * (1 - tk('cura') * 0.012) }; eu.vx = eu.vy = 0;
  } else if (d.tipo === 'remedio') {
    const pior = FER.pior(eu);
    if (eu.sangra < 0.03 && eu.vida > 0.97 && eu.ferida[pior] < 0.1 && !VER.febril()) { som.nao(); aviso('Nada doendo. Melhor guardar.', 2); return; }
    treina('cura', 0.3); eu.sangra = 0; eu.vida = Math.min(1, eu.vida + (d.forte ? 0.4 : 0.2)); eu.ferida[pior] = Math.max(0, eu.ferida[pior] - (d.forte ? 0.7 : 0.4)); gasta(); som.enfaixa();
    aviso(VER.cura() ? 'Você sua frio, treme uma última vez, e o verde sai da vista.' : d.forte ? 'Doce, grossa. O corte fecha feito casca.' : 'Amarga de fechar o olho. O machucado esfria.', 2.5);
  } else if (d.tipo === 'tala') {
    if (eu.tala) { som.nao(); aviso((FER.naTala(eu) === 'braco' ? 'O braço' : 'A perna') + ' já está com tala.', 2); return; }
    const onde = FER.tala(eu); if (!onde) { som.nao(); aviso('Nada para imobilizar agora.', 2); return; }
    treina('cura', 0.5);
    e.it.q--; if (e.it.q <= 0) corpo.grade.l.splice(corpo.grade.l.indexOf(e), 1);
    som.enfaixa(); aviso('A tala segura ' + (onde === 'braco' ? 'o braço' : 'a perna') + '. Vai sarar bem mais rápido.', 3);
  } else if (BIO.usaItem(e, leva, gasta)) return;
  else if (VAZ.usaItem(e)) return;
  else if (e.it.id === 'rojao') { if (eu.sub) return aviso('Aqui dentro, não.', 2); return VID.DU.rojao(); }
  else if (UTI.usaItem(e, gasta)) return;
  else if (e.it.id === 'martelo') { if (PN.aberto) fechaPainel(); BAS.martelo(); return;
  } else if (e.it.id === 'pederneira') {
    if (conta(corpo.grade, 'lenha') < 3) { som.nao(); aviso('Precisa de três lenhas. Galho seco de arbusto serve.', 3); return; }
    if (PN.aberto) fechaPainel();
    comecaMontar(); return;
  } else if (d.tipo === 'mapa') {   // ler um mapa comprado: revela no seu mapa um lugar ou os veios mais perto ainda não vistos
    const achou = leMapa(e.it.id, e.it.de);
    if (!achou) { som.nao(); aviso('O mapa não mostra nada que você já não conheça.', 3); return; }
    e.it.q--; if (e.it.q <= 0) corpo.grade.l.splice(corpo.grade.l.indexOf(e), 1);
    som.menu(); aviso(achou, 4.5 + Math.max(0, achou.length - 90) * 0.03);
  } else if (d.tipo === 'luz') { if (!corpo.lampiaoAceso && !NOR.acende()) return; corpo.lampiaoAceso = !corpo.lampiaoAceso; som.menu(); aviso(corpo.lampiaoAceso ? 'Lampião aceso.' : 'Lampião apagado.', 1.5); }
  if (PN.aberto) desenhaPainel();
}
// de que lado está quem vende: o nome e o símbolo que aparecem no balcão. Quem não é das facções grandes vai só com o nome
const CASA_LIVRE = { nome: 'Cidades livres', img: 'simbolo_cidades_livres' }, daF = (nome, img) => ({ nome, img });
const FACCAO_DA_LOJA = { ferrugem: daF('Ferrugem', 'simbolo_ferrugem'), quartel: daF('Ferrugem, o Forte', 'simbolo_ferrugem'), tenaz: daF('Ferrugem, a Forja', 'simbolo_ferrugem'), lua: daF('Bandidos', 'simbolo_bandidos'), fendas: daF('Filhos do Sal', 'simbolo_filhos_do_sal'),
  cumbuca: daF('Beira-Funda'), olinda: daF('Vila Queimada'), maresia: daF('Gente do porto'), vidro: daF('Peregrinos'), feira: daF('Povo da feira'),
  guilda: daF('Guilda das Caravanas', 'simbolo_guilda'), perolino: daF('Império da Arca', 'simbolo_imperio'), alva: daF('Império da Arca', 'simbolo_imperio'), seiva: daF('Os da Folha'), zaira: daF('Povo do pano azul'), serra: daF('Serraria'), remanso: daF('Por conta própria'), zinco: daF('Rua de zinco'), mosteiro: daF('Peregrinos'), mascate: daF('Por conta própria') };
function abreLoja(quem) {
  const grupo = ['ferrugem', 'quartel', 'tenaz'].includes(quem) ? 'ferrugem' : quem === 'lua' ? 'bandidos' : quem === 'fendas' ? 'fendas' : quem === 'guilda' ? 'guilda' : ['seiva', 'remanso', 'serra', 'zaira'].includes(quem) ? 'verde' : ['perolino', 'alva'].includes(quem) ? 'imperio' : 'moradores', r = grupo === 'fendas' ? Math.max(G.fendas.canta ? 0.6 : 0, G.rep.fendas) : grupo === 'verde' ? (quem === 'seiva' ? Math.max(0, G.verde.conf) : 0) : G.fama(grupo), l = G.lojas[quem];
  if (quem === 'fendas' && G.fendas.conf < 0.6) l.grade.l = l.grade.l.filter(e => e.it.id !== 'casacoMuda');   // v66: a pele que eles trocam não é para qualquer um
  if (grupo === 'moradores' && r < -0.5) { som.nao(); aviso('"Aqui você não compra. O Ponto Final inteiro sabe o que você fez."', 3.5); return; }
  l.faccao = FACCAO_DA_LOJA[quem] || CASA_LIVRE;   // de quem é o balcão, com o símbolo
  l.mul = (1 - 0.15 * r) * (1 - tk('comercio') * 0.004); l.mulV = (1 + 0.25 * r) * (1 + tk('comercio') * 0.006);
  const falta = COMC.naLoja(quem); if (falta && falta.diz) aviso(falta.diz, 3.6); l.vendi = (v, id) => COMC.vendi(quem, v, id);   // o que está faltando nessa praça
  l.estrada = id => EST.precoEstrada(quem, id) * (quem === 'quartel' && CIN.falta() && ['ferro', 'aco'].includes(id) ? 1.7 : 1) * (quem === 'zinco' && ARC.seca() && ['moringa', 'cantil'].includes(id) ? 1.6 : 1) * (id === 'madeira' && VER.falta() && grupo !== 'verde' ? 1.35 : 1) * (falta && falta.id === id ? falta.mul : 1);
  if (grupo === 'imperio' && ARC.malvisto()) l.mul *= 1.5;   // v60: na Arca o preço olha a roupa
    // v54: chegou caravana, baixa; não chegou, sobe
  // v53: o mercado do lugar. Vender muito da mesma coisa baixa o preço ali; uns três dias e ele volta.
  const lug = LUGAR_DA_LOJA[quem];
  if (lug) {
    const merc0 = G.mercado[lug] || (G.mercado[lug] = {});
    l.somaNivel = (id, n) => Math.min(1, n + 0.03 + (ITENS[id].val || 0) / 400);
    l.nivel = id => merc0[id] || 0; l.vendeu = id => { merc0[id] = l.somaNivel(id, merc0[id] || 0); };
  }
  l.entende = sabe('comercio', 1); l.raro = sabe('comercio', 3); HAB.guardada(quem, l);   // v67
  G.cunhasLoja = eu.corpo.cunhas;
  abrePainel(ctxPainel, 'inventario', l);
}

// ---------- pausa, saves e opções ----------
function abrePausa(sel = 0) {
  abreMenu({ titulo: 'Pausa', sel, pausa: true, opcoes: [
    { txt: 'Continuar', f: () => {} },
    { txt: 'Personagem e mochila', f: () => abrePainel(ctxPainel, 'personagem') },
    { txt: 'Como funciona', f: () => SAB.abre(() => abrePausa(2)) },
    { txt: 'Como construir', f: () => BAS.comoConstruir(true, () => abrePausa(3)) },
    { txt: 'Salvar', f: () => menuEspacos('Salvar em qual espaço?', salvaNo, false) },
    { txt: 'Carregar', f: () => menuEspacos('Carregar qual espaço?', n => carregaEspaco(n), true) },
    { txt: 'Levar jogo salvo', f: () => menuEspacos('Levar qual jogo?', n => mostraTexto(n), true) },
    { txt: 'Trazer jogo salvo', f: () => importar() },
    { txt: 'Opções', f: () => abreOpcoes() },
    { txt: 'Voltar ao início', f: () => abreMenu({ titulo: 'Voltar ao início?', pausa: true, rodape: 'O que não foi salvo se perde.', opcoes: [
      { txt: 'Continuar jogando', f: () => abrePausa(9) }, { txt: 'Encerrar a minha história', desc: 'Ouvir como foi a sua vida no deserto. Depois dá para continuar jogando.', f: encerra }, { txt: 'Salvar e sair', f: () => { const vai = n => salvaNo(n, telaInicio); if (G.espaco) vai(G.espaco); else menuEspacos('Salvar em qual espaço?', vai, false); } }, { txt: 'Sair sem salvar', f: () => telaInicio() }], aoVoltar: () => abrePausa(9) }) },
  ] });
}
function abreOpcoes(sel = 0, volta = () => abrePausa(8)) {
  const liga = (k, nome, desc) => ({ txt: nome, info: OPC[k] ? 'ligado' : 'desligado', desc, manter: true, f: () => {
    OPC[k] = !OPC[k]; guardaOpc(); if (k === 'nitido') { TELA.leve = !OPC.nitido; ajusta(); } $('fps').classList.toggle('on', OPC.fps);
    if (G.modo === 'inicio') musica('menu', OPC.musica);
    abreOpcoes(G.menu.sel, volta);
  } });
  const volume = (nome, le, poe, desc) => ({ txt: nome, info: NIVEL[le()][0], desc, manter: true, f: () => {
    poe((le() + 3) % 4); guardaOpc(); poeVolumes();
    if (G.modo === 'inicio') musica('menu', OPC.musica);
    abreOpcoes(G.menu.sel, volta);
  } });
  abreMenu({ titulo: 'Opções', sel, pausa: true, tipo: 'opcoes', opcoes: [
    liga('calor', 'Ar tremendo de calor', 'Perto do meio-dia, o longe ondula. Desligue se incomodar.'),
    liga('numeros', 'Dano em número', 'Quanto cada golpe tirou, em cima de quem apanhou. O mesmo número da ficha da arma.'),
    liga('tremor', 'Tela tremendo', 'A tela treme quando você leva um golpe ou quando o chão estremece.'),
    liga('vibrar', 'Vibração do controle', 'O controle vibra nos golpes e no tremor da areia.'),
    liga('nitido', 'Personagens nítidos', 'Pessoas e bichos com todos os detalhes. Desligue se o jogo ficar lento.'),
    liga('sombras', 'Sombras do sol', 'Cada coisa deita uma sombra que gira com o sol: comprida de manhã e de tarde, curta ao meio-dia. Desligue se o jogo pesar.'),
    liga('minimapa', 'Minimapa', 'Um mapa redondo no canto de baixo à esquerda, com o que você já viu, os lugares e a seta de para onde está olhando.'),
    liga('ajuda', 'Ajuda da primeira vez', 'Na primeira vez que uma coisa acontece, uma linha embaixo diz qual botão resolve. Cada uma aparece uma vez só.'),
    volume('Música', () => (OPC.musica ? nivelDe(OPC.volMusica) || 3 : 0), v => { OPC.musica = v > 0; if (v) OPC.volMusica = v; }, 'Alaúde, flauta e tambor, compostos na hora. Alto, médio, baixo ou desligado.'),
    volume('Sons', () => nivelDe(OPC.volSons), v => { OPC.volSons = v; }, 'Golpes, passos, vento, bichos e fogueira. Alto, médio, baixo ou desligado.'),
    document.fullscreenEnabled && { txt: 'Tela cheia', info: document.fullscreenElement ? 'ligada' : 'desligada', desc: 'Esconde o navegador. Esc sai da tela cheia.', manter: true, f: () => { (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen()).then(() => G.menu && G.menu.titulo === 'Opções' && abreOpcoes(G.menu.sel, volta), () => aviso('O navegador não deixou. Aperte F11.', 3)); } },
    { txt: 'Trocar botões', info: 'teclado e controle', desc: 'Põe cada comando na tecla ou no botão que você preferir.', f: () => { const i = document.fullscreenEnabled ? 11 : 10; abreBotoes(() => abreOpcoes(i, volta)); } },
    liga('fps', 'Contador de fps', 'Mostra no canto quantos quadros por segundo o jogo está desenhando.'),
    liga('membros', 'Perder membros', 'Quem cai de novo com o braço ou a perna já em mau estado pode perder. Dá para pôr uma peça no lugar. Desligado, ninguém perde nada.'),
    { txt: 'Jogar sem internet', info: 'guardar', desc: 'Guarda o jogo inteiro neste computador.', f: () => vaiSemNet(() => abreOpcoes(99, volta)) },
    { txt: 'Voltar', f: volta },
  ], aoVoltar: volta });
}
function salvaNo(n, depois) {
  const vai = () => { if (!SAVE.grava(n, dadosSave())) { som.nao(); aviso('O navegador não deixou gravar: falta espaço, ou a janela é anônima. Use Levar jogo salvo e guarde o texto.', 7); return; } G.espaco = n; aviso('Jogo salvo.', 2); if (typeof depois === 'function') depois(); };
  const d = SAVE.le(n); if (n === G.espaco || !d && !SAVE.quebrado(n)) return vai();
  abreMenu({ titulo: 'Gravar por cima?', pausa: true, rodape: 'O jogo que estava no Espaço ' + n + ' se perde.', opcoes: [{ txt: 'Gravar por cima', info: SAVE.resumo(n), f: vai }, { txt: 'Escolher outro espaço', f: () => menuEspacos('Salvar em qual espaço?', m => salvaNo(m, depois), false) }], aoVoltar: () => menuEspacos('Salvar em qual espaço?', m => salvaNo(m, depois), false) });
}
// 02/01/2027: o jogo se salva sozinho num espaço só dele, de cinco em cinco minutos, ao acordar e quando você sai da janela
let autoT = 0, disseCtrl = false, FORA = false;   // FORA: a janela do jogo não está na frente, e o mundo espera (mesmo no meio de uma conversa)
const podeAuto = () => G.modo === 'jogo' && !G.evento && !eu.caido && !CRI.aberto() && !ESPERA;
function salvaSozinho(ja) { if (!podeAuto() || !ja && (eu.vida < 0.3 || bandidos.some(b => !b.caido && !b.oculto && b.ia === 'luta' && !!b.sub === !!eu.sub && dist(b, eu) < 900))) return; autoT = 0; SAVE.grava(SAVE.AUTO, { ...dadosSave(), de: G.espaco || 0 }); }
// saiu da janela, ou o controle desligou: o jogo se guarda e abre a pausa, para ninguém apanhar sozinho
function saiu(porque) { if (G.modo !== 'jogo' || window.__mvp && __mvp.pausaTeste) return; if (!porque) salvaSozinho(true); if (!G.menu && !G.fala && !PN.aberto && !G.evento && !eu.caido && !BAS.aberto() && !SAB.aberto() && !CRI.aberto() && !ESPERA) { abrePausa(); if (porque) aviso(porque, 4); } }
document.addEventListener('visibilitychange', () => { if (document.hidden) saiu(); }); addEventListener('blur', () => { FORA = true; saiu(); }); addEventListener('focus', () => { FORA = false; }); addEventListener('pointerdown', () => { FORA = false; }, true); addEventListener('keydown', () => { FORA = false; }, true); addEventListener('pagehide', () => salvaSozinho(true));
addEventListener('storage', ev => { if (G.modo === 'jogo' && ev.newValue && (ev.key === 'rahal-mvp-espaco' + G.espaco || ev.key === 'rahal-mvp-espacoauto')) aviso('O Rahal está aberto em outra aba, e ela gravou por cima do mesmo jogo. Feche uma das duas.', 7); });
E.caiuPad = () => saiu('O controle desligou.');
// trocar botões: escolhe a linha, aperta a tecla (ou o botão) nova; quem estava lá fica com a antiga
const BOTOES = [['Andar para cima', 'KeyW'], ['Andar para a esquerda', 'KeyA'], ['Andar para baixo', 'KeyS'], ['Andar para a direita', 'KeyD'], ['Correr', 'ShiftLeft'], ['Rolar', 'Space', 1], ['Golpe', 'KeyJ', 0], ['Golpe forte', 'KeyK', 2], ['Bloquear', 'KeyL', 5], ['Travar a mira', 'KeyQ', 11], ['Trocar de arma', 'KeyF', 10], ['Usar', 'KeyE', 3], ['Agachar', 'KeyC', 4], ['Menu do personagem', 'Tab', 8], ['Mapa', 'KeyM'], ['Construir', 'KeyB'], ['Ordens', 'KeyO']];
function abreBotoes(volta, sel = 0) {
  const fim = i => { E.captura = null; guardaOpc(); abreBotoes(volta, i); };
  abreMenu({ titulo: 'Trocar botões', sel, pausa: true, tipo: 'botoes', rodape: 'Escolha uma linha e aperte a tecla nova. A troca vale também dentro dos menus.', opcoes: [
    ...BOTOES.map(([n, t, p], i) => ({ txt: n, info: nome('t', t) + (p === undefined ? '' : ' · ' + nome('p', p)), manter: true, f: () => {
      $('menuRodape').textContent = n + ': aperte a tecla nova' + (p === undefined ? '' : ', ou o botão do controle') + '. Esc desiste.';
      E.captura = (qual, c) => { limpa(); if (c === 'Escape' || qual === 't' && /^(F\d|Meta|OS)/.test(c) || qual === 'p' && (p === undefined || c === 9 || c >= 12)) { if (c !== 'Escape') som.nao(); return fim(i); } troca(qual, c, qual === 't' ? t : p); som.achou(); fim(i); };
    } })),
    { txt: 'Voltar ao padrão', f: () => { TROCA.t = {}; TROCA.p = {}; fim(0); } }, { txt: 'Voltar', f: volta }], aoVoltar: volta });
}
function menuEspacos(titulo, f, soCheios) {
  abreMenu({ titulo, pausa: true, opcoes: (soCheios && SAVE.le(SAVE.AUTO) ? [1, 2, 3, SAVE.AUTO] : [1, 2, 3]).map(n => ({ txt: n === SAVE.AUTO ? 'Salvo sozinho' : 'Espaço ' + n, foto: fotoDoSave(n), info: SAVE.resumo(n), off: soCheios && !SAVE.le(n), porque: 'Espaço vazio.', f: () => f(n) }))
    .concat([{ txt: 'Voltar', f: () => abrePausa() }]), aoVoltar: () => abrePausa() });
}
function mostraTexto(n) {
  abreMenu({ titulo: 'Levar jogo salvo', pausa: true, html: '<p>Copie este texto e guarde onde quiser:</p><textarea id="saveTexto" readonly></textarea>',
    opcoes: [{ txt: 'Voltar', f: () => abrePausa(5) }], aoVoltar: () => abrePausa(5) });
  $('saveTexto').value = SAVE.texto(n); $('saveTexto').select();
}
function importar() {
  abreMenu({ titulo: 'Trazer jogo salvo', pausa: true, html: '<p>Cole o texto do jogo salvo aqui e escolha o espaço:</p><textarea id="importTexto"></textarea>',
    opcoes: [1, 2, 3].map(n => ({ txt: 'Guardar no espaço ' + n, info: SAVE.resumo(n), manter: true, f: () => {
      try { const t = $('importTexto').value, entra = () => { SAVE.importa(n, t); aviso('Jogo trazido.', 2); fechaMenu(); abrePausa(4); }; SAVE.confere(t); if (SAVE.le(n) || SAVE.quebrado(n)) abreMenu({ titulo: 'Gravar por cima?', pausa: true, rodape: 'O jogo que estava no Espaço ' + n + ' se perde.', opcoes: [{ txt: 'Gravar por cima', info: SAVE.resumo(n), f: entra }, { txt: 'Voltar', f: () => abrePausa(6) }], aoVoltar: () => abrePausa(6) }); else entra(); } catch (e) { som.nao(); aviso('Esse texto não é um jogo salvo do Rahal, ou veio cortado.', 2.5); }
    } })).concat([{ txt: 'Voltar', f: () => abrePausa(6) }]), aoVoltar: () => abrePausa(6) });
}
const serGrade = gr => ({ gw: gr.gw, gh: gr.gh, l: gr.l.map(e => { const x = serIt(e.it); return [e.it.id, e.it.q, e.x, e.y, e.it.gira ? 1 : 0, ...(typeof x === 'object' ? [x] : [])]; }) });
const desGrade = s => { const gr = novaGrade(s.gw, s.gh); gr.l = s.l.filter(e => Array.isArray(e) && ITENS[e[0]]).map(([id, q, x, y, gira, ex]) => ({ it: Object.assign(ex ? desIt(ex) : novoItem(id), { q, gira: !!gira }), x, y })); return gr; };
const serCorpo = c => ({ grade: serGrade(c.grade), eq: Object.fromEntries(Object.entries(c.eq).map(([k, it]) => [k, it ? serIt(it) : null])), cunhas: c.cunhas, agua: c.agua, lampiaoAceso: c.lampiaoAceso });
const desCorpo = s => ({ grade: desGrade(s.grade), eq: Object.fromEntries(Object.entries(s.eq).map(([k, x]) => [k, x ? desIt(x) : null])), cunhas: s.grade.l.some(e => e[0] === 'cunha') ? 0 : s.cunhas || 0, agua: s.agua, lampiaoAceso: s.lampiaoAceso });
// o que só se faz uma vez por dia (caixote furtado, tamareira) e a prateleira de cada loja: carregar o jogo não devolve nada
const UMA_VEZ = () => M.coisas.filter(c => c.usa === 'furto' || c.usa === 'tamareira');
const chaveUV = c => Math.round(c.x) + ',' + Math.round(c.y);
function dadosSave() {
  return {
    bencao: G.bencao || 0, aguaPere: G.aguaPere || 0, umaVez: Object.fromEntries(UMA_VEZ().map(c => [chaveUV(c), c.usa === 'furto' ? c.furtadoDia : c.colheuDia]).filter(([, d]) => d > 0)), lojas: Object.fromEntries(Object.entries(G.lojas).map(([k, l]) => [k, serGrade(l.grade)])),
    min: G.min, dia: G.dia, amanheceu: G.amanheceu, q: G.q, tentEng: G.tentEng, esteiraGratis: G.esteiraGratis, caixaPega: G.caixaPega,
    conversa: G.conversa, visto: SAVE.encurta(G.visto), vistoSub: SAVE.encurta(G.vistoSub), noChao: [...G.noChao, ...UTI.soltos()].map(c => ({ id: c.id, q: c.q, x: c.x, y: c.y, ...(c.it ? { it: serIt(c.it), brilha: !!c.brilha } : {}) })), lendas: G.lendas, colheu: G.colheu, veios: M.veios.map(v => v.carga), contratos: G.contratos, presos: G.presos, proxProcurado: G.proxProcurado, rep: G.rep, repBandidos: G.repBandidos, suspeita: G.suspeita, ferida: eu.ferida, tala: eu.tala || false,
    ...Object.fromEntries(NOSSOS.map(joca => [joca.nosso, { preso: joca.preso, modo: joca.modo, sub: !!joca.sub, x: joca.x, y: joca.y, vida: joca.vida, arma: joca.corpo.eq.arma1 ? serIt(joca.corpo.eq.arma1) : null,
      arma2: joca.corpo.eq.arma2 ? serIt(joca.corpo.eq.arma2) : null, grade: serGrade(joca.corpo.grade), tatica: joca.tatica || 'junto', ...joca.J.dados(serIt) }])), juntos: !!G.juntos,
    eu: { raca: eu.raca, cara: eu.cara, foto: meuRetrato(true) || undefined, sub: !!eu.sub, x: eu.x, y: eu.y, dir: eu.dir, vida: eu.vida, sangra: eu.sangra, need: eu.need, corpo: serCorpo(eu.corpo) },
    montes: M.MONTES.map(m => m.vazioDia),
    lore: G.lore, disse: G.disse || {}, esgotou: G.esgotou || {}, pecasCasco: G.pecasCasco || {}, naveVista: G.naveVista || {},
    cargas: CARGAS.map(c => ({ dono: c.dono, modo: c.modo, x: Math.round(c.x), y: Math.round(c.y), fome: c.fome, sede: c.sede, ferido: c.ferido, oleo: c.oleo || 0, sub: !!c.sub, grade: serGrade(c.grade) })),
    treino: G.treino, hab: G.hab, queima: G.queima || 0,
    tormenta: G.tormenta || null, achados: G.achados || [],
    carcacas: (G.carcacas || []).map(c => ({ ...c, t0: +c.t0.toFixed(4), comido: +c.comido.toFixed(4) })),
    feras: FERAS.map(f => (f.morto ? f.morreuDia : -1)), cao: { dono: CAO.dono, modo: CAO.modo, confia: CAO.confia, x: Math.round(CAO.x), y: Math.round(CAO.y), fome: CAO.fome, sede: CAO.sede, ferido: CAO.ferido },
    fogueiras: M.fogos.filter(f => f.feita).map(f => ({ x: Math.round(f.x), y: Math.round(f.y), fim: f.fim })),
    casa: G.casa, bau: serGrade(G.bau),
    pes: G.pes, ens: SAB.dados(), bio: BIO.dados(), vp: VPE.dados(), reg: VID.dados(), cobre: G.cobre, mercado: G.mercado || {}, fendas: G.fendas || { conf: 0 }, estradas: G.estradas, donos: G.donos, emb: G.emb, can: G.can, temp: TEM.dados(), din: DIN.dados(), cinz: G.cinz, arca: G.arca, verde: G.verde, base: BAS.dados(), dunas: G.dunas, funda: G.funda, itn: UTI.dados(), dest: DES.dados(), lemb: G.lemb, gv: G.gv, seg: G.seg, riv: G.riv, cat: CAT.dados(), cart: G.cart, vaz: G.vaz, com: COMC.dados(), fac: FAC.dados(), solo: SOLO.dados(), esc: ESC.dados(), resp: RESP.dados(), marcas: MRC.dados(), memb: MEMB.dados(),
    merc: (m => m ? { id: m.id, ate: G.merc.ate, modo: m.modo, tatica: m.tatica || 'junto', sub: !!m.sub, x: Math.round(m.x), y: Math.round(m.y), vida: m.vida, ferida: m.ferida || null } : null)(merc()),
    bandidos: bandidos.map(b => ({ x: b.x, y: b.y, vida: b.vida, caido: b.caido, revistado: b.revistado, ...(b.caido ? b.oculto ? { some: 1 } : { morreu: b.morreuT ?? null, ...(b.acordaEm ? { ac: Math.round(b.acordaEm) } : {}) } : {}), ...(b.caido && b.caiuT ? { ct: b.caiuT } : {}), ...(b.trocou ? { tr: 1 } : {}), furia: !!b.furia, ...(b.vez ? { vez: b.vez } : {}), arma: b.corpo.eq.arma1 ? serIt(b.corpo.eq.arma1) : null, ...(b.leva && b.leva.length ? { leva: b.leva.map(serIt) } : {}), ...(BOL.resto(b) ? { bolsos: serGrade(b.bolsos) } : {}) })),
  };
}
// o corpo no chão volta como estava. Save de antes de 24/12/2026 não guardava isso: na primeira semana dá para saber quem ficou sem corpo
function corpoDoSave(o, b, d) {
  o.morreuT = null; o.acordaEm = b.ac || 0; o.caiuT = b.ct || 0; o.trocou = !!b.tr; if ((o.vez || 0) !== (b.vez || 0)) { o.vez = b.vez || 0; poeCara(o); } if (!b.caido) return;
  if (b.some) o.oculto = true;
  else if (b.morreu !== undefined) { o.oculto = false; o.morreuT = b.morreu; }
  else if (d.dia <= 7 && b.vida === 0 && b.revistado && !(d.carcacas || []).some(c => Math.abs(c.x - b.x) < 2 && Math.abs(c.y - b.y) < 2)) { o.oculto = false; o.morreuT = agoraDia(); deixaCorpo(o); o.oculto = true; }
}
function aplicaSave(d) {
  novoJogo(d.eu && d.eu.raca, d.eu && d.eu.cara && !d.eu.cara.antiga ? d.eu.cara : null); if (d.eu && d.eu.cara && d.eu.cara.antiga) eu.cara = { ...AP.arruma({ ...d.eu.cara, raca: eu.raca }), antiga: true, gratis: true };
  Object.assign(G, { min: d.min, dia: d.dia, amanheceu: d.amanheceu, q: Object.assign({ chefe: 0 }, d.q), tentEng: d.tentEng, esteiraGratis: d.esteiraGratis,
    caixaPega: d.caixaPega, conversa: Object.assign({ armeiro: 0, joca: 0 }, d.conversa), noChao: (d.noChao || []).map(c => { const it = c.it && desIt(c.it); return { ...c, ...(it ? { it, id: it.id } : {}) }; }).filter(c => ITENS[c.id]), lendas: { ...(d.lendas || {}) }, colheu: { ...(d.colheu || {}) } });
  escondePresa();
  for (const f of d.fogueiras || []) acendeFogueira(f.x, f.y, f.fim);
  G.lore = { ...LORE_INICIO, ...(d.lore || {}) }; G.disse = { ...(d.disse || {}) };
  if (d.donos) G.donos = JSON.parse(JSON.stringify(d.donos));   // a loja das Fendas depende disto
  CART.comeca(d.cart); G.visto = SAVE.estende(d.visto, GW * GH);   // as lojas olham o que você já conhece
  G.estradas = { ...G.estradas, falta: (d.estradas && d.estradas.falta) || {} }; G.esgotou = d.esgotou || {}; DIN.comeca(d.din); abasteceLojas();
  if (d.lojas) for (const k in d.lojas) if (G.lojas[k] && d.lojas[k]) G.lojas[k].grade = desGrade(d.lojas[k]);
  G.bencao = +d.bencao || 0; G.aguaPere = +d.aguaPere || 0; for (const c of UMA_VEZ()) { const x = d.umaVez && +d.umaVez[chaveUV(c)]; if (x) c[c.usa === 'furto' ? 'furtadoDia' : 'colheuDia'] = x; }
  G.dunas = d.dunas ? { vento: +d.dunas.vento || 0, parada: +d.dunas.parada || 0 } : null;   // as vidas olham o vento antes de as dunas começarem
  G.pecasCasco = d.pecasCasco || {}; G.naveVista = d.naveVista || {};
  G.mercado = JSON.parse(JSON.stringify(d.mercado || {})); G.fendas = { conf: 0, ...(d.fendas || {}) }; M.bomba.parada = !!G.fendas.canta;
  CARGAS.forEach((c, i) => { const x = (d.cargas || [])[i];
    if (x) Object.assign(c, { dono: !!x.dono, modo: x.modo || 'segue', x: x.x, y: x.y, fome: x.fome || 0, sede: x.sede || 0, ferido: x.ferido || 0, oleo: x.oleo || 0, nada: !!x.dono && !!CARGA[c.carga].anda, sub: !!x.sub, grade: x.grade ? desGrade(x.grade) : novaCarga(c.carga) });
    else Object.assign(c, { dono: false, modo: 'segue', x: c.casa.x, y: c.casa.y, fome: 0, sede: 0, ferido: 0, oleo: 0, nada: false, sub: false, grade: novaCarga(c.carga) }); });
  G.queima = d.queima || 0;
  G.treino = { ...(d.treino || {}) };
  (d.feras || []).forEach((m, i) => { const f = FERAS[i]; if (f && m >= 0 && f !== CAO) Object.assign(f, { morto: true, morreuDia: m, caido: true, vida: 0, ia: 'morto', oculto: !!d.carcacas }); });
  G.carcacas = (d.carcacas || []).filter(c => FOLHA[c.folha]);
  G.tormenta = d.tormenta || null; G.torm = 0;
  if (d.achados) { G.achados = d.achados; achadoN = Math.max(0, ...G.achados.map(a => a.id || 0)); } else semeiaAchados();
  G.cenas = []; G.trilhas = []; trilhasDoDia();
  for (const b of bandidos) if (b.caido && b.morreuT == null) b.morreuT = agoraDia();
  if (d.cao) Object.assign(CAO, { dono: !!d.cao.dono, modo: d.cao.modo || 'segue', confia: d.cao.confia || 0, x: d.cao.x, y: d.cao.y, fome: d.cao.fome || 0, sede: d.cao.sede || 0, ferido: d.cao.ferido || 0 });
  if (d.contratos) { G.contratos = JSON.parse(JSON.stringify(d.contratos)); proxContrato = 1 + Math.max(0, ...G.contratos.oferta.concat(G.contratos.aceitos).map(c => c.id)); }
  G.presos = d.presos !== undefined ? d.presos : d.preso ? 1 : 0; G.proxProcurado = d.proxProcurado || 0; levanta(bandidos[4]);
  Object.assign(G, { rep: novaRep(d.rep), repBandidos: d.repBandidos || 0, suspeita: d.suspeita || false });
  eu.ferida = FER.le(d.ferida); eu.tala = d.tala || false;
  M.veios.forEach((v, k) => { v.carga = d.veios && d.veios[k] !== undefined ? d.veios[k] : MINERIO[v.min].carga; });
  G.juntos = !!d.juntos;
  for (const joca of NOSSOS) { const dj = d[joca.nosso]; if (!dj || dj.preso) continue;
    Object.assign(joca, { preso: false, agachado: false, modo: dj.modo, sub: !!dj.sub, x: dj.x, y: dj.y, vida: dj.vida, caido: false });
    joca.corpo.eq.arma1 = dj.arma ? desIt(dj.arma) : null; joca.corpo.eq.arma2 = dj.arma2 ? desIt(dj.arma2) : null;
    joca.corpo.grade = dj.grade ? desGrade(dj.grade) : MOCHILA_JOCA(); joca.tatica = dj.tatica || 'junto'; joca.J.le(dj, desIt); arrumaJoca(joca); joca.jaula.img = IMG.jaula_aberta; joca.jaula.usa = null;
  }
  G.visto = SAVE.estende(d.visto, GW * GH); G.vistoSub = SAVE.estende(d.vistoSub, GWS * GHS);
  Object.assign(eu, { sub: !!d.eu.sub, x: d.eu.x, y: d.eu.y, dir: d.eu.dir, ang: d.eu.dir * Math.PI / 4, vida: d.eu.vida, sangra: d.eu.sangra, need: d.eu.need, corpo: moedasNaMochila(desCorpo(d.eu.corpo)), caido: false, acao: null, estado: 'livre' });
  (d.montes || []).forEach((v, i) => { if (M.MONTES[i]) M.MONTES[i].vazioDia = v; });
  (d.bandidos || []).forEach((b, i) => { if (!bandidos[i]) return; Object.assign(bandidos[i], { x: b.x, y: b.y, vida: b.vida, caido: b.caido, revistado: b.revistado, ia: b.caido ? 'caido' : 'ronda', acao: null, estado: 'livre', st: {}, furia: !!b.furia, apresentou: false }); bandidos[i].corpo.eq.arma1 = b.arma ? desIt(b.arma) : null; bandidos[i].leva = (b.leva || []).map(desIt); bandidos[i].bolsos = b.bolsos ? desGrade(b.bolsos) : null; if (!b.caido) bandidos[i].oculto = false; corpoDoSave(bandidos[i], b, d); });
  for (const b of bandidos) if (b.n >= 5 && (b.cacado && qd(b.cacado) >= 2 || b.boss === 'capataz' && G.q.capataz || b.grupo === 'raspagem' && G.fendas.canta && (b.caido || G.fendas.canta < G.dia))) some(b);
  SAB.comeca(d.ens, true); CEN.comeca(); PES.comeca(d.pes); BIO.comeca(d.bio); VPE.comeca(d.vp); COB.comeca(d.cobre); VID.comeca(d.reg); EST.comeca(d.estradas); DON.comeca(d.donos); EMB.comeca(d.emb); CAN.comeca(d.can); TEM.comeca(d.temp); CIN.comeca(d.cinz || {}); ARC.comeca(d.arca || {}); VER.comeca(d.verde || {}); BAS.comeca(d.base); FOG.arruma(); DUN.comeca(d.dunas); NOR.comeca(d.funda); UTI.comeca(d.itn); PRO.comeca(d.gv); SEG.comeca(d.seg); RIV.comeca(d.riv); CAT.comeca(d.cat); VAZ.comeca(d.vaz); COMC.comeca(d.com); FAC.comeca(d.fac); SOLO.comeca(d.solo); BOL.limpa(); RESP.comeca(d.resp); MRC.comeca(d.marcas);   // v54, v55, v59, v60, v62, v63
  poePresos();
  G.casa = d.casa || null; G.bau = d.bau ? desGrade(d.bau) : novaGrade(10, 8);
  if (d.merc && cidadao(d.merc.id)) { const c = cidadao(d.merc.id); G.merc = { id: c.id, ate: d.merc.ate };
    Object.assign(c, { contratado: true, modo: d.merc.modo || 'segue', tatica: d.merc.tatica || 'junto', sub: !!d.merc.sub, x: d.merc.x, y: d.merc.y, vida: d.merc.vida || 1, ferida: FER.le(d.merc.ferida), caidoT: 0, cd: 1, lado: 1, ladoT: 0 }); }
  M.caixaF.oculto = G.caixaPega;
  G.lemb = d.lemb ? d.lemb.map(l => ({ ...l })) : null; DES.comeca(d.dest); if (!d.lemb) DES.antigas(); HAB.comeca(d.hab);   // v61
  MEMB.comeca(d.memb); ESC.comeca(d.esc);   // por último: eles aparecem ao seu lado
  cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
}
function carregaEspaco(n) {
  const d = SAVE.le(n);
  if (!d) { aviso('Esse espaço está vazio.', 2); return; }
  aplicaSave(d); G.espaco = n === SAVE.AUTO ? d.de || 0 : n; autoT = 0; G.modo = 'jogo'; G.evento = null;
  $('inicio').classList.remove('on'); esperaTodos();
}
// Abrir um save: a tela fica escura e o mundo parado até o desenho de cada um que aparece ter chegado da internet.
// (Sem isto, você e os companheiros passavam os primeiros segundos invisíveis, só com a sombra.)
let ESPERA = 0, COBRE = 0;   // COBRE: você acordou em outro lugar, e a tela só abre com o chão e as pessoas de lá desenhados (até 2,5 s)
function esperaTodos() {
  ESPERA = performance.now() + 20000;   // internet muito ruim: abre assim mesmo
  const e = $('escuro'); e.style.transition = 'none'; e.classList.add('on'); e.textContent = 'Carregando…';
}
function todosProntos() {
  if (!M.chao.inteiro(eu.x - VW / 2 - 60, eu.y - VH / 2 - 60, VW + 120, VH + 120)) return false;   // (com uma folga: o calor ondula o chão e a câmera balança)
  const naTela = p => !p.oculto && !!p.sub === !!eu.sub && Math.abs(p.x - eu.x) < VW / 2 + 80 && Math.abs(p.y - eu.y) < VH / 2 + 130;
  if (HEROI.vindo(corpoEu()) && !HEROI.vestida('eu', vesteEu())) return false;
  for (const j of NOSSOS) if (naTela(j) && HEROI.vindo(j.camada) && !HEROI.vestida(j.nosso, vesteJoca(j))) return false;
  return !gente.some(p => naTela(p) && p !== eu && !p.nosso && (p.arte && !ARTE.falhou(p.arte) ? !arteDe(p) : FOLHA[p.folha].img === VAZIO));
}
function espera() {   // um quadro com o mundo parado; diz se ainda falta alguém
  if (performance.now() < ESPERA && !todosProntos()) return true;
  ESPERA = 0; const e = $('escuro'); e.textContent = ''; e.style.transition = ''; e.classList.remove('on'); aviso('Jogo carregado.', 2); return false;
}
// na tela de título, já busca os desenhos do último save: quando você clica em Continuar, eles estão aqui
function adianta(d) {
  if (!d || !d.eu) return;
  try {
    const pede = (raca, corpo, quem) => corpo && HEROI.adianta(raca, vestido(corpo).camadas, quem);
    { const c = d.eu.cara && !d.eu.cara.antiga ? AP.arruma(d.eu.cara) : null, corpo = desCorpo(JSON.parse(JSON.stringify(d.eu.corpo))); HEROI.adianta(c ? AP.corpoDe(c) : (RACAS[d.eu.raca] || RACAS.humano).folha, vestido(corpo, [], '', null, c).camadas); }
    for (const j of NOSSOS) { const x = d[j.nosso]; if (x && !x.preso && Math.hypot(x.x - d.eu.x, x.y - d.eu.y) < 900) pede(j.camada, j.corpo); }
    if (d.cao && d.cao.dono) ARTE.pede('cao', performance.now() / 1000);
  } catch (e) { /* um save estranho não atrapalha o título */ }
}
// ---------- criar o personagem (criacao.js) ----------
const ROUPA_PROVA = { trapo: [], viajante: ['jaqueta', 'calca', 'botas', 'bolsos'], armadura: ['placas', 'grevas', 'botasCano'] };
const PROVAS = Object.fromEntries(Object.entries(ROUPA_PROVA).map(([k, l]) => { const eq = { cabeca: null, tronco: null, pernas: null, pes: null, arma1: null, arma2: null, mochila: null }; for (const id of l) eq[ITENS[id].slot || ITENS[id].tipo] = novoItem(id); return [k, { eq, camadas: true }]; }));
RET.ligaRetrato(mapaDeCores);
// a pessoa viva no meio da tela: com a roupa de prova, andando, correndo ou lutando. false: ainda está chegando (fica a última que apareceu)
function pintaProva(c, cara, rid, q, dir, armada) {
  const u = HEROI.veste({ raca: AP.corpoDe(cara), esc: AP.escala(cara), ...vestido(PROVAS[rid], [], '', null, cara) }, 'prova'), A = u && HEROI.quadro(u, q, dir, mapaDeCores); if (!A) return false;
  if (c.width !== 720) { c.width = 720; c.height = 832; } const r = c.getContext('2d'); r.setTransform(4, 0, 0, 4, 0, 0); r.imageSmoothingEnabled = false; r.clearRect(0, 0, 180, 208);
  r.fillStyle = 'rgba(20,10,4,.42)'; r.beginPath(); r.ellipse(90, 189, 34, 9, 0, 0, 6.283); r.fill(); ARTE.desenha(r, A, A.k, 90, 189);
  const mao = HEROI.ancora(u, A.q, dir).mao, W = armada && ARMA_IMG.facao; if (W && W.col[A.q] !== undefined) poePeca(r, 'facao', A.q, dir, 90 + mao[0], 189 + mao[1]);
  return HEROI.vestida('prova', u);
}
const CRI = criaCriacao({ racas: RACAS, som, aviso, abreMenu: o => abreMenu(o), fechaMenu: () => fechaMenu(), menuAberto: () => !!G.menu, pinta: pintaProva, roupa: (rid, cara) => vestido(PROVAS[rid], [], '', null, cara),
  voz: c => { const v = PES.voz(c); som.grito(v); for (let i = 0; i < 5; i++) setTimeout(() => som.fala(v), 420 + i * 95); }, fechou: () => { HEROI.dispensa('prova'); RET.solta(eu.raca); } });
let CARA_MEIO = null;
function criaPersonagem() {
  RET.pede('humano');
  CRI.abre({ cara: CARA_MEIO || { ...AP.PRONTOS[0] }, abas: AP.ABAS.map(a => a[0]), fim: 'Começar', aoSair: () => telaInicio(), aoFim: cara => {
    const vai = () => { CARA_MEIO = null; novoJogo(cara.raca, cara); vesteEu(); $('inicio').classList.remove('on'); comecaAbertura(() => { G.modo = 'jogo'; aviso('A nordeste do poço, um ônibus parado brilha no sol.', 5); }); };
    if (cara.nome) { vai(); return true; }
    cara.nome = AP.nomeAoAcaso(cara); vai(); return true;   // sem nome, o mundo dá um
  } });
}
// o barbeiro: a mesma tela, só com o que dá para mudar sentado numa cadeira ('tudo': quem vem de um save antigo monta a cara inteira, uma vez)
function telaDoBarbeiro(jeito, mudou) {
  const tudo = jeito === 'tudo', antes = AP.texto(eu.cara), c0 = { ...eu.cara };
  CRI.abre({ cara: c0, abas: tudo ? ['corpo', 'cabelo', 'marcas', 'antes'] : ['cabelo', 'marcas'], nao: tudo ? ['passado', 'motivo'] : ['cic', 'num', 'sardas'], titulo: tudo ? 'Quem é você?' : 'No espelho rachado', fim: 'Está bom assim', sorteia: tudo,
    aoFim: n => { const novo = { ...n, raca: eu.raca }; delete novo.antiga; delete novo.gratis; if (!tudo && AP.texto(novo) === antes) return true; eu.cara = AP.arruma(novo); FOTO.k = ''; vesteEu(); mudou(); return true; } });
}
// o seu retrato, com a roupa que está vestindo: no menu, no diário, nas falas e nos saves. Enquanto não chega, o da raça
const FOTO = { k: '', url: '', mini: '' };
function meuRetrato(mini = false) {
  const velha = `arte/retratos/jogador_${eu.raca}.jpg?v=95`; if (!eu.cara || eu.cara.antiga) return mini ? '' : velha;
  const v = vestido(eu.corpo, [], '', null, eu.cara), k = AP.texto(eu.cara) + v.camadas.join() + JSON.stringify(v.cores);
  if (k !== FOTO.k) { const c = RET.quadrado(eu.cara, v); if (!c) return mini ? FOTO.mini : velha; const p = document.createElement('canvas'); p.width = p.height = 72; const x = p.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(c, 0, 0, 72, 72); Object.assign(FOTO, { k, url: c.toDataURL('image/png'), mini: p.toDataURL('image/jpeg', 0.8) }); }
  return mini ? FOTO.mini : FOTO.url;
}
const fotoDoSave = n => { const d = SAVE.le(n); return d && d.eu.foto && /^data:image\/jpeg;base64,[\w+/=]+$/.test(d.eu.foto) ? d.eu.foto : d ? `arte/retratos/jogador_${RACAS[d.eu.raca] ? d.eu.raca : 'humano'}.jpg?v=95` : null; };
// ---------- a cena do menu inicial: só a pintura do Muse, com um zoom lento (feito no CSS) ----------
// ---------- o diário do mundo (aba Mundo) e a abertura ----------
const imagemEu = p => (p.retrato ? { url: meuRetrato(), inteira: true } : imagemDe(p, eu.raca));
const LORE_INICIO = { reino: 1, secagem: 1, torre: 1, imperio: 1, correntes: 1, voce: 1 };
const LORE_CONVERSA = { odete: ['guilda', 'cascos'], cobrador: 'dizimo', lua: 'correntes', joana: 'vila', tobias: 'estacao', sesh: 'filhos', varo: 'filhos', anselmo: ['debaixo', 'osdebaixo'], dimas: 'ferrugem', armeiro: 'ferrugem', kesh: 'filhos', ishka: ['filhos', 'cemiterio'], vela: 'peregrinos', mirela: ['guilda', 'cemiterio'], tonha: 'dizimo', osha: 'filhos', tesh: 'filhos', rukh: 'raspagem' };
function aprende(id, nome) {
  if (Array.isArray(id)) { id.forEach(i => aprende(i, nome)); return; }
  if (!id || !PAGINA[id] || G.lore[id]) return;
  G.lore[id] = 1; SEG.contou(id, nome); IMS.anotou();
}
const viuLugar = p => { const l = LUGAR[p.lugar]; return !!l && !!G.visto[Math.floor(l.y / CEL) * GW + Math.floor(l.x / CEL)]; };
function vePaginas() {   // páginas que abrem ao ver um lugar
  for (const p of PAGINAS) if (p.lugar && !G.lore[p.id]) { const l = LUGAR[p.lugar]; if (l && G.visto[Math.floor(l.y / CEL) * GW + Math.floor(l.x / CEL)]) aprende(p.id); }
}
const paginasAbertas = () => PAGINAS.filter(p => G.lore[p.id]);
function mundoHTML(sel) {
  const ab = paginasAbertas(), p = ab[Math.min(sel, ab.length - 1)];
  const lista = PAGINAS.map(q => G.lore[q.id] ? `<li data-i="${ab.indexOf(q)}" class="${q === p ? 'sel' : ''}">${q.titulo}</li>` : '<li class="fechada">? ? ?</li>').join('');
  const simb = p && p.simbolo && urlSimbolo(p.simbolo), rostos = p && p.rostos ? `<div class="mundoRostos">${p.rostos.map(r => `<img src="${urlRetrato(r)}" alt="">`).join('')}</div>` : '';
  const ver = p ? SEG.versoes(p.id) : [], fonte = p ? SEG.fonte(p) : '', textoDe = q => (q.porRaca ? PES.pagina() || q.porRaca[eu.raca] || q.texto : q.longe && !viuLugar(q) ? q.longe : q.texto);
  const pag = p ? `<div class="mundoQuadro" style="${estiloImagem(imagemEu(p))}">${simb ? `<img class="mundoSimbolo" src="${simb}" alt="">` : ''}</div>${rostos}<h3>${p.titulo}</h3>${fonte ? `<p class="fonte">${fonte}</p>` : ''}${textoDe(p).map(t => `<p>${t}</p>`).join('')}` : '';
  return `<div class="mundo"><ul class="mundoLista">${lista}</ul><div class="mundoPagina${ver.length ? ' estreita' : ''}">${pag}</div>${ver.length ? `<div class="mundoDitos"><h4>O que me contaram</h4>${ver.map(v => `<p>“${v.txt}”<small>${v.quem}</small></p>`).join('')}</div>` : ''}</div>`;
}
function comecaAbertura(fim, l = ABERTURA) {
  G.modo = 'abertura'; G.ab = { i: -1, t: 0, fim, espera: 0.4, l };
  $('abertura').classList.add('on');
  $('abDica').innerHTML = `<span>${tecla('E', 'A')} continua</span><span>${tecla('Esc', 'B')} pula</span>`;
  $('abertura').onclick = () => G.ab && G.ab.espera <= 0 && quadroSeguinte();
  quadroSeguinte();
}
function quadroSeguinte() {
  const a = G.ab; a.i++; a.t = 0; a.espera = 0.35;
  if (a.i >= a.l.length) { fimAbertura(); return; }
  const q = a.l[a.i], im = q.pagina ? imagemEu(PAGINA[q.pagina]) : { url: 'arte/menu/fundo_menu.jpg?v=95', inteira: true };
  const el = $('abQuadro'); el.classList.remove('on'); el.setAttribute('style', estiloImagem(im)); void el.offsetWidth; el.classList.add('on');
  a.dura = q.dura || 9.5;
  $('abTexto').innerHTML = q.linhas.map((l, k) => `<p style="animation-delay:${0.6 + k * 1.6}s">${l}</p>`).join('');
  som.menu();
}
function aberturaPasso(dt) {
  const a = G.ab; if (!a) return;
  a.t += dt; a.espera -= dt;
  if (a.espera > 0) return;
  if (A.pausa() || A.volta()) { fimAbertura(); return; }
  if (A.ok() || a.t > a.dura) quadroSeguinte();
}
function fimAbertura() {
  const a = G.ab; G.ab = null;
  $('abertura').classList.remove('on'); $('abQuadro').classList.remove('on');
  if (a && a.fim) a.fim();
}

// o desfecho (fim.js): quadros com a vida desta partida, a conta dela, e a escolha de continuar
function encerra() {
  const volta = () => { G.modo = 'jogo'; aviso('O dia continua.', 2); };
  FIM.guarda(); comecaAbertura(() => { G.modo = 'jogo'; abreMenu({ titulo: 'Uma vida no Rahal', pausa: true, tipo: 'fim', html: FIM.html(), opcoes: [{ txt: 'Continuar vivendo', f: volta }, { txt: 'Salvar', f: () => menuEspacos('Salvar em qual espaço?', salvaNo, false) }, { txt: 'Voltar ao início', f: () => telaInicio() }], aoVoltar: volta }); }, FIM.capitulos());
}
function telaInicio() {
  musica('menu', OPC.musica);
  G.min = 17.4 * 60;   // o título fica no fim de tarde, com a luz dourada
  G.modo = 'inicio'; $('inicio').classList.add('on');
  const ult = SAVE.ultimo(), temSave = [1, 2, 3, SAVE.AUTO].some(n => SAVE.le(n));
  if (ult) adianta(SAVE.le(ult));
  abreMenu({ titulo: '', tipo: 'inicio', opcoes: [
    ult && SAVE.le(ult) && { txt: 'Continuar', info: SAVE.resumo(ult), f: () => carregaEspaco(ult) },
    { txt: 'Novo jogo', f: criaPersonagem },
    { txt: 'Carregar jogo', off: !temSave, porque: 'Nenhum jogo salvo ainda.', f: () => abreMenu({ titulo: 'Carregar jogo', opcoes: [1, 2, 3, SAVE.AUTO].map(n => ({ txt: n === SAVE.AUTO ? 'Salvo sozinho' : 'Espaço ' + n, foto: fotoDoSave(n), info: SAVE.resumo(n), off: !SAVE.le(n), porque: 'Espaço vazio.', f: () => carregaEspaco(n) })).concat([{ txt: 'Voltar', f: telaInicio }]), aoVoltar: telaInicio }) },
    { txt: 'Opções', f: () => abreOpcoes(0, telaInicio) },
    { txt: 'Jogar sem internet', f: () => vaiSemNet(telaInicio) },
    FIM.historias().length && { txt: 'Histórias vividas', f: () => abreMenu({ titulo: 'Histórias vividas', html: FIM.parede(), opcoes: [{ txt: 'Voltar', f: telaInicio }], aoVoltar: telaInicio }) },
    { txt: 'Créditos', f: creditos },
  ], aoVoltar: telaInicio });
}
// 30/12/2026: guardar o jogo inteiro no navegador, para jogar sem internet (offline.js e sw.js). O download continua com este menu fechado.
let ondeSemNet = null;
function abreSemNet(volta = telaInicio) {
  ondeSemNet = volta; const o = SEMNET.est, c = SEMNET.conta();
  const texto = !SEMNET.da() ? 'Este navegador não deixa guardar o jogo. Tente no Chrome ou no Edge, fora da janela anônima.'
    : { nada: 'Guarda o jogo inteiro neste computador (uns 810 MB, uma vez só). Depois é só abrir este mesmo endereço, neste mesmo navegador, mesmo sem internet. Os jogos salvos continuam os mesmos.',
      velho: 'Há uma versão nova. Baixe para ela também abrir sem internet: só vem o que mudou.',
      baixando: 'Baixando. Não feche esta página até terminar.',
      pronto: 'Pronto. O jogo inteiro está guardado aqui. Pode desligar a internet e abrir este mesmo endereço, neste mesmo navegador.',
      erro: o.erro }[o.fase];
  abreMenu({ titulo: 'Jogar sem internet', semnet: true, pausa: volta !== telaInicio, html: `<p class="semnetTexto">${texto}</p>${o.fase === 'baixando' || o.fase === 'erro' && o.total ? `<div class="semnetBarra"><i style="width:${(c.parte * 100).toFixed(1)}%"></i></div><p class="semnetConta">${c.feito} de ${c.total} MB</p>` : ''}`,
    opcoes: [SEMNET.da() && ['nada', 'velho', 'erro'].includes(o.fase) && { txt: o.fase === 'erro' ? 'Continuar baixando' : o.fase === 'velho' ? 'Baixar a versão nova' : 'Baixar agora', f: () => { SEMNET.baixa(); abreSemNet(volta); } }, { txt: 'Voltar', f: volta }], aoVoltar: volta });
}
let faseSemNet = '';
SEMNET.aoMudar(() => {
  const o = SEMNET.est, mudou = o.fase !== faseSemNet; faseSemNet = o.fase;
  if (G.menu && G.menu.semnet) {
    const b = document.querySelector('.semnetBarra i');
    if (mudou || !b) abreSemNet(ondeSemNet); else { const c = SEMNET.conta(); b.style.width = (c.parte * 100).toFixed(1) + '%'; document.querySelector('.semnetConta').textContent = `${c.feito} de ${c.total} MB`; }
  } else if (mudou && o.fase === 'pronto') aviso('O jogo inteiro está guardado: já dá para jogar sem internet.', 6);
  else if (mudou && o.fase === 'erro') aviso('O download parou. Abra "Jogar sem internet" para continuar.', 6);
});
const vaiSemNet = volta => { SEMNET.olha().then(() => abreSemNet(volta)); };
function creditos() {
  abreMenu({ titulo: 'Créditos', aoVoltar: telaInicio, html: `<div class="creditos">
    <p><b>Rahal</b>: um jogo do Caio.</p>
    <p><b>Ideia, direção e testes:</b> Caio.</p>
    <p><b>Código, arte em 3D (Blender) virada pixel art, sons e música feitos no navegador:</b> Claude, trabalhando com o Caio.</p>
    <p><b>Fontes:</b> Cinzel e Alegreya Sans (licença OFL).</p>
    <p>Feito para rodar no navegador, no teclado e mouse ou no controle.</p>
    <p><i>"Rahal" quer dizer o que anda, o viajante.</i></p></div>`,
    opcoes: [{ txt: 'Voltar', f: telaInicio }] });
}

// ---------- eventos que escurecem a tela: dormir, desmaiar, nocaute ----------
function comecaEvento(tipo, extra = {}) {
  // caiu ou dormiu com uma conversa, um menu ou a mochila aberta: fecha tudo, senão a tela escura fica presa atrás
  if (G.fala) fechaFala(); if (G.menu) fechaMenu(); if (PN.aberto) fechaPainel();
  if (G.q.escamados === 2 && cidadao('sesh').preso) soltaPresos();   // a conversa foi cortada no meio: eles vão embora do mesmo jeito
  G.evento = { tipo, t: 0, feito: false, ...extra };
  eu.acao = null; eu.estado = 'livre'; eu.alvoMouse = null; eu.vx = eu.vy = 0; eu.bloqueando = false; eu.trava = null;
  $('escuro').classList.add('on'); $('dica').classList.remove('on');
}
function passaTempo(min) {
  const depois = G.dia * 1440 + G.min + min;
  G.dia = Math.floor(depois / 1440); G.min = depois % 1440;
  passoCao(min); passoCargas(min); EST.pula(min); COMC.pula(min); FAC.pula(); SOLO.pula(); RIV.pula(); COM.pula(min);
  const ultimo = G.min >= 360 ? G.dia : G.dia - 1;
  if (ultimo > G.amanheceu) amanhecer(ultimo);
}
// horas de trabalho na bancada também dão fome, sede e sono
function trabalhou(min) { passaTempo(min); const h = min / 60, n = eu.need, maq = raca().maquina; n.fome = Math.max(n.fome, Math.min(0.95, n.fome + 0.035 * h)); if (!maq) n.sede = Math.max(n.sede, Math.min(0.95, n.sede + 0.05 * h)); n.sono = Math.max(n.sono, Math.min(0.95, n.sono + 0.035 * h)); }
// passaram horas: ninguém fica plantado onde estava. Quem vive num lugar volta para ele; quem anda pela cidade está em outro canto.
// (as estradas, as patrulhas e as caravanas têm a conta delas, em estradas.js e emboscada.js)
function mundoAnda() {
  const noite = ehNoite(); CAT.acordam(true);
  for (const b of bandidos) {
    if (b.caido || b.oculto || b.apagado || b.chefe && b.ia === 'luta' || ['estrada', 'escolta', 'patrulha', 'pedagio'].includes(b.grupo) || doPortao(b) || b.papel || b.cobra) continue;
    const l = noite && !b.vigia ? lugarFogoDe(b) : b.casa; let x = l.x, y = l.y;
    if (!noite) for (let k = 0; k < 8; k++) { const a = R() * 6.283, r = 60 + R() * 200, px = l.x + Math.cos(a) * r, py = l.y + Math.sin(a) * r * 0.6; if (dentroTunel(px, py) === !!b.sub) { x = px; y = py; break; } }
    Object.assign(b, { x, y, vx: 0, vy: 0, ia: 'ronda', viu: 0, alvo: null, alvoLuta: null, estado: 'livre', acao: null, bloqueando: false, dorme: false }); empurra(b, M.coisas, []);
  }
  for (const f of FERAS) if (f.inimigo && !f.caido && !f.oculto && !f.presa && dist(f, eu) < 2400 && !FERA[f.fera].sob && f.ia !== 'voa') {
    Object.assign(f, { x: f.casa.x + entre(-160, 160), y: f.casa.y + entre(-100, 100), vx: 0, vy: 0, ia: 'ronda', come: null, estado: 'livre', acao: null }); empurra(f, M.coisas, []);
  }
  for (const c of [celeste, ...cidadaos.filter(n => n.fendas)]) if (c.rotina && !c.oculto && !c.indo && !c.volta) { c.prox = (c.prox + 1 + (R() * (c.rotina.length - 1) | 0)) % c.rotina.length; [c.x, c.y] = c.rotina[c.prox]; c.espera = 5 + R() * 20; }
  for (const p of passantes) if (!p.oculto && !p.indo && !p.volta) { const [x, y] = ESQUINAS[R() * ESQUINAS.length | 0]; Object.assign(p, { x: x + entre(-110, 110), y: y + entre(-60, 60), alvo: null }); empurra(p, M.coisas, gente); }
}
// o que te derrubou, em uma frase, para a queda não ser um mistério
function comoFoi() {
  const u = eu.ultimo; eu.ultimo = null; if (!u || G.t - u.t > 20) return '';
  const de = u.fera ? 'Foi uma investida' + (u.costas ? ' pelas costas' : '') : u.arma === 'flecha' ? 'Foi uma flecha' : 'O último golpe foi de ' + u.arma.toLowerCase();
  return de + (u.fera ? '' : u.costas ? ', pelas costas' : u.aberto ? ', com a sua guarda aberta' : '') + '. ';
}
// quem estava com você na queda continua ao seu lado; quem ficou esperando longe, ou noutro andar, continua onde estava
function juntoDoCaido(vida) { for (const j of soltos()) { if (!!j.sub === !!eu.sub && dist(j, eu) < (j.modo === 'segue' ? 3000 : 500)) Object.assign(j, { x: eu.x - 60 * j.canto, y: eu.y + 20, caido: false, vida: vida(j), estado: 'livre', acao: null }); } }
// um erro no meio de um evento (dormir, cair) não pode deixar a tela preta para sempre: ele aparece no console e o dia segue
function eventoPasso(dt) { const ev = G.evento; try { eventoAnda(dt); } catch (erro) { console.error(erro); ev.feito = true; if (typeof ev.msg !== 'string') ev.msg = 'Você acorda no mesmo lugar.'; COBRE = COBRE || performance.now() + 500; if (eu.caido) { eu.caido = false; eu.vida = Math.max(0.3, eu.vida); } if (ev.t > 2.6) G.evento = null; } }
function eventoAnda(dt) {
  const ev = G.evento; ev.t += dt;
  if (ev.t > 1.6 && !ev.feito) {
    ev.feito = true;
    const n = eu.need, corpo = eu.corpo;
    let msg = '';
    if (ev.tipo === 'sono') {
      const ate = hora() >= 18 || hora() < 5 ? (360 - G.min + 1440) % 1440 : 360;
      passaTempo(ate);
      if (raca().maquina) { n.sono = 0; n.fome = clamp(n.fome + 0.12, 0, 0.92); n.sede = 0; }   // desligado a noite toda: esfria, mas não se conserta
      else {
        n.sono = 0; n.fome = clamp(n.fome + 0.18, 0, 0.92); n.sede = clamp(n.sede + 0.22, 0, 0.92);
        FER.dorme(eu, ev.casa ? 0.15 : ev.seguro ? 0.3 : 0.55);
        eu.vida = Math.min(1, eu.vida + (ev.casa ? 0.7 : 0.45)); eu.sangra *= 0.3;
      }
      const roubo = !ev.seguro && !SOLO.so() && bandidos.some(b => !b.caido) && Math.hypot(eu.x - AC.x, eu.y - AC.y) < 1800 && R() < 0.55 && corpo.cunhas > 0;
      if (roubo) { const perde = Math.ceil(corpo.cunhas / 2); corpo.cunhas -= perde; msg = 'Você acorda com a mochila aberta. Levaram metade das cunhas.'; }
      else msg = ev.msg ? ev.msg : ev.casa ? 'Você acorda na sua cama, com o sol entrando pelo buraco do telhado. Pela primeira vez em muito tempo, sem pressa.' : raca().maquina ? (ev.seguro ? 'Você religa descansado. Lá fora alguém passa café.' : 'Você religa com areia nas juntas, mas inteiro.') : ev.seguro ? 'Você acorda descansado, com cheiro de café vindo da barraca.' : 'Você acorda com areia no cabelo, mas inteiro.';
      if (ev.caiu && !raca().maquina) { n.sono = 0.3; eu.vida = Math.min(eu.vida, 0.75); n.sede = Math.min(0.92, n.sede + 0.1); }   // cair de sono na areia não é noite de sono
      msg += MEMB.dormiu(eu); for (const j of soltos()) MEMB.dormiu(j);
      VER.dormiu(ev.seguro || ev.casa); dosDois(J => J.dormiu(ev.casa ? 0.15 : ev.seguro ? 0.3 : 0.55, ev.casa ? 0.7 : 0.45));
      mundoAnda();
      if (G.espaco && SAVE.grava(G.espaco, dadosSave())) msg += ' (Jogo salvo no Espaço ' + G.espaco + ', por cima do anterior.)'; setTimeout(salvaSozinho, 1500);
      som.dormir();
    } else if (ev.tipo === 'travessia') {   // v53: o Rukh leva você pelo sal
      const de = { x: eu.x, y: eu.y }; passaTempo(240);
      n.fome = clamp(n.fome + 0.12, 0, 0.92); n.sede = raca().maquina ? n.sede : clamp(n.sede + 0.1, 0, 0.92);
      const L = LUGAR.estacao, x = L.x + 260, y = L.y + 420;
      for (let k = 0; k <= 24; k++) descobre(G.visto, de.x + (x - de.x) * k / 24, de.y + (y - de.y) * k / 24, 700);
      Object.assign(eu, { x, y, sub: false }); empurra(eu, M.coisas, []);
      amigos().filter(a => !a.sub && a.modo !== 'espera' && a.modo !== 'fica').forEach((a, i) => Object.assign(a, { x: eu.x - 70 - i * 50, y: eu.y + 30 + (i % 2) * 40, vx: 0, vy: 0 }));
      msg = 'Quatro horas de branco, atrás das pegadas do Rukh. Ele para onde o sal acaba, aponta a estação e volta sozinho.';
    } else if (ev.tipo === 'membro') {   // o prazo passou: o braço ou a perna não deu para salvar. Você acorda onde estava
      const m = MEMB.M(eu); passaTempo(180); mundoAnda(); eu.vida = Math.max(0.45, Math.min(eu.vida, 0.6)); eu.furtivo = 20; eu.furtivoEm = { x: eu.x, y: eu.y }; som.desmaio();
      msg = 'Você apaga de dor e acorda horas depois, no mesmo lugar. ' + (m.fio ? MEMB.perde(eu, m.fio.p, 'fio') : '');
    } else if (ev.tipo === 'desmaio' && (msg = VAZ.resgate())) {   // v74: caído de sede no Vazio, alguém acha você (ou não)
    } else if (ev.tipo === 'desmaio') {
      passaTempo(180); mundoAnda(); eu.furtivo = 20; eu.furtivoEm = { x: eu.x, y: eu.y }; n.sede = raca().maquina ? 0.35 : 0.68; eu.vida = clamp(eu.vida - 0.4, 0.3, 0.5); const agoraT = G.dia * 1440 + G.min, deNovo = agoraT - (n.caiu ?? -9999) < 1440; n.caiu = agoraT;   // acorda no mesmo lugar, e fraco
      msg = raca().maquina ? 'Você religa horas depois, no mesmo lugar, com a chapa ainda morna. Fique longe do sol do meio-dia.' : 'Você acorda horas depois, no mesmo lugar, com a boca rachada. Alguém que passou deixou um gole na sua boca. Ache água logo.';
      if (deNovo && corpo.cunhas > 3) { corpo.cunhas -= Math.ceil(corpo.cunhas * 0.25); som.moeda(); msg = raca().maquina ? 'Você religa no mesmo lugar, com a bolsa aberta. Quem jogou água em você cobrou por ela, e cobrou bem.' : 'Você acorda no mesmo lugar, com a bolsa aberta. Quem deu a água desta vez cobrou por ela, e cobrou bem.'; }
    } else if (ev.tipo === 'nocaute' && ev.cela) {   // v61: as Correntes prendem
      passaTempo(180); Object.assign(eu, { caido: false, vida: 0.35, sangra: 0, fol: 1 }); msg = DES.prende(ev.cela) + RIV.derrubou(ev.quem);
    } else if (ev.tipo === 'nocaute' && ['quartel', 'arca', 'serra', 'folha', 'duna'].includes(ev.por)) {   // v59: os do Forte jogam você para fora; v62: a serra e os da Folha também
      const daArca = ev.por === 'arca' ? ARC.noChao() : ['serra', 'folha'].includes(ev.por) ? VER.noChao(ev.por) : ev.por === 'duna' ? DUN.noChao() : null;   // antes de passar o tempo: a hora da multa é agora
      passaTempo(300); Object.assign(eu, { caido: false, vida: 0.3, sangra: 0, agachado: false, fol: 1, furtivo: 30 }); eu.sub = false; if (ev.por === 'folha') eu.vida = 0.8;
      msg = (daArca || CIN.noChao()) + (ev.por === 'quartel' ? RIV.derrubou(ev.quem) : ''); eu.furtivoEm = { x: eu.x, y: eu.y }; amigos().filter(a => !a.sub && a.modo !== 'espera' && a.modo !== 'fica').forEach((a, i) => Object.assign(a, { x: eu.x - 60 - i * 45, y: eu.y + 20, caido: false, vida: Math.max(a.vida, 0.4), estado: 'livre', acao: null }));
    } else if (ev.tipo === 'nocaute') {
      // fingir de morto: você fica no chão até o perigo ir embora e acorda no mesmo lugar (sem ser levado para longe)
      const noTunel = eu.sub;
      passaTempo(240);
      eu.caido = false; eu.vida = 0.3; eu.sangra = 0; eu.agachado = false; eu.fol = 1; eu.furtivo = 30; eu.furtivoEm = { x: eu.x, y: eu.y };
      const cobrou = ev.por === 'bandido' && DIN.levaram();
      if (cobrou) msg = cobrou;
      else if (ev.por === 'bandido') {
        const levou = corpo.cunhas; corpo.cunhas = 0;
        const comida = ['pao', 'carne', 'tamaras'].reduce((n, id) => { const k = conta(corpo.grade, id); tira(corpo.grade, id, k); return n + k; }, 0);
        const ladrao = ev.quem && ev.quem.inimigo && !ev.quem.caido ? ev.quem : bandidos.filter(b => !b.caido).sort((a, b) => dist(a, eu) - dist(b, eu))[0], pegou = assalta(ladrao), rival = RIV.derrubou(ladrao, levou);
        msg = (noTunel ? 'Você se fingiu de morto no chão do túnel. ' : 'Você se fingiu de morto. ') + (levou || pegou || comida ? 'Reviraram seus bolsos e levaram ' + ([levou && 'as cunhas', comida && 'a comida'].filter(Boolean).join(' e ') || 'o que tinha') + (rival ? '.' + rival : pegou ? '. Um do bando levou também: ' + nomeIt(pegou).toLowerCase() + '. Derrube e reviste quem levou para ter de volta.' : '. Saia daí antes que voltem.') : 'Reviraram seus bolsos, não acharam nada e foram embora. Saia daí antes que voltem.');
        for (const b of bandidos) if (!b.caido) { b.ia = 'volta'; b.vida = 1; }
        juntoDoCaido(j => 0.4);
      } else if (ev.por === 'bicho') {   // derrubado por bicho: alguém te arrastou até o lugar com gente mais perto
        for (const f of FERAS) if (f.inimigo && !f.caido) { f.ia = 'volta'; f.x = f.casa.x; f.y = f.casa.y; }
        eu.ferida.pernas = Math.max(eu.ferida.pernas, 0.3); eu.ferida.lado = eu.ferida.lado || (R() < 0.5 ? 'e' : 'd');
        juntoDoCaido(j => Math.max(j.vida, 0.4));
        if (CAO.dono && CAO.modo !== 'fica') Object.assign(CAO, { x: eu.x + 50, y: eu.y + 30, caido: false, vida: Math.max(CAO.vida, 0.4), estado: 'livre', acao: null });
        msg = 'Você ficou imóvel, sem respirar. O bicho cheirou, perdeu o interesse e voltou para a toca. Você acorda mordido e cheio de areia, no mesmo lugar.';
      } else if (ev.por === 'casco') {   // v49: o Casco selvagem só defende a nave dele
        for (const b of bandidos) if (b.grupo === 'cascos' && !b.caido) { b.ia = 'volta'; b.vida = Math.max(b.vida, 0.6); }
        juntoDoCaido(j => Math.max(j.vida, 0.4));
        msg = 'Você parou de se mexer. O Casco ficou um tempo parado em cima, estalando, e voltou para a nave dele. Você acorda moído, no mesmo lugar.';
      } else msg = 'Você apaga ali mesmo e acorda horas depois, fraco, no mesmo lugar.';
    }
    if (ev.tipo === 'nocaute') { mundoAnda(); msg = comoFoi() + msg; if (!ev.cela) DES.lembra({ bandido: 'Caí na mão de um bandido. Acordei com os bolsos do avesso.', bicho: 'Um bicho me derrubou. Fiquei quieto até ele perder o gosto.', casco: 'Um Casco selvagem me derrubou e voltou para a nave dele.', quartel: 'Os soldados do Forte me jogaram para fora do muro.', arca: 'A guarda da Arca me largou na rua de zinco.', serra: 'Os da serra me deixaram na beira do mato, com o bolso mais leve.', duna: 'O chão das dunas abriu a boca. Acordei na beira, cuspido.', folha: 'Uma picada no pescoço, e acordei na estrada. Alguém no Verde não me quer por perto.' }[ev.por] || 'Apaguei no meio do caminho e acordei no mesmo lugar.'); if (ev.por !== 'folha') { const antes = { ...G.dest.grave }; msg += DES.marca(ev.por) + MEMB.queda(eu, ev.quem, antes); } }
    cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
    COBRE = performance.now() + 2500;   // quem abre a tela é o laço, quando o lugar estiver pronto
    ev.msg = msg;
  }
  if (ev.feito && ev.t > 2.4) { aviso(ev.msg, ev.msg.length > 130 ? 6.5 + Math.max(0, ev.msg.length - 200) * 0.025 : 4.5); G.evento = null; }
}
// o bandido que te achou no chão leva uma roupa (nunca o trapo) ou a coisa de mais valor da mochila; fica com ele até ser revistado
function assalta(b) {
  if (!b) return null;
  const corpo = eu.corpo, val = it => (ITENS[it.id].val || 0) * (1 + (it.rar || 0));
  const roupas = ['cabeca', 'tronco', 'pes', 'pernas', 'arma2'].map(k => [k, corpo.eq[k]]).filter(([k, it]) => it && it.id !== 'tanga');
  const naBolsa = corpo.grade.l.filter(e => ITENS[e.it.id].tipo !== 'missao' && !['agua', 'cantil'].includes(e.it.id) && val(e.it) >= 6);
  const opcoes = [...roupas.map(([k, it]) => ({ it, k })), ...naBolsa.map(e => ({ it: e.it, e }))].sort((a, b) => val(b.it) - val(a.it));
  const o = opcoes[0]; if (!o) return null;
  if (o.k) corpo.eq[o.k] = null; else corpo.grade.l.splice(corpo.grade.l.indexOf(o.e), 1);
  (b.leva = b.leva || []).push(o.it);
  // v49: o bicho de carga perto de você também é revirado (o ladrão leva a peça mais cara da carga)
  for (const f of CARGAS) if (f.dono && !f.sub && dist(f, eu) < 700) {
    const e = f.grade.l.filter(e => ITENS[e.it.id].tipo !== 'missao').sort((a, c) => val(c.it) - val(a.it))[0];
    if (e) { f.grade.l.splice(f.grade.l.indexOf(e), 1); b.leva.push(e.it); G.roubouCarga = f.nome; }
  }
  return o.it;
}
function dormir(seguro, casa = false) {
  if (eu.need.sono < 0.3) { aviso('Você não está com sono.', 2); return; }
  comecaEvento('sono', { seguro, casa });
}
function dormirNaEsteira() {
  const corpo = eu.corpo;
  if (eu.need.sono < 0.3) { aviso('Você não está com sono.', 2); return; }
  if (!G.esteiraGratis) {
    if (corpo.cunhas < 2) { som.nao(); aviso('A Dona Celeste cobra duas cunhas pela esteira.', 3); return; }
    corpo.cunhas -= 2; som.moeda();
  }
  eu.x = M.coisas.find(c => c.usa === 'esteira').x;
  dormir(true);
}
function amanhecer(dia = G.dia) {
  G.amanheceu = dia;
  DON.dia();   // v55: antes de alguém levantar, quem manda em cada lugar
  for (const m of M.MONTES) if (m.vazioDia >= 0 && G.dia - m.vazioDia >= 3) m.vazioDia = -1;   // v46: a sucata volta em 3 dias
  MEMB.dia(); EMB.dia(); CAN.dia(); CIN.dia(); ARC.dia(); VER.dia(); BAS.dia(); CAT.dia(); VID.dia(); DUN.dia(); NOR.dia(); UTI.dia(); PRO.dia(); VAZ.dia(); VPE.dia(); COB.dia(); COMC.dia(); FAC.dia(); SOLO.dia();
  for (const b of bandidos) if (b.caido && !(b.procurado && (b.carregado || !b.oculto && b.acorda > G.t)) || b.grupo === 'raspagem' && G.fendas.canta && b.ia !== 'luta' && !naTela(b)) levanta(b);   // v53: sem a bomba, os raspadores desmontam e vão embora
  arrastaCorpos();
  for (const v of M.veios) { const m = MINERIO[v.min]; if (dia % m.cada === 0) v.carga = Math.min(m.carga, v.carga + m.volta); }
  renovaMural();
  for (const c of CALANGOS) if (!c.vivo) Object.assign(c, { vivo: true, x: c.casa.x, y: c.casa.y, corre: 0 });
  if (G.suspeita === true) { G.suspeita = R() < 0.6 ? 'falou' : false; if (G.suspeita) mudaFama('moradores', -0.15); }
  voltamFeras();
  passoCarcacas();
  DIN.dia(); abasteceLojas();
  for (const m of Object.values(G.mercado || {})) for (const id of Object.keys(m)) if ((m[id] -= 0.34) <= 0) delete m[id];   // v53: o preço volta
  fimDoContrato();
  fimDoAluguel();
  tempestadeDoDia(); repoeAchados(); trilhasDoDia(); cenaDeBriga();
}

// ================= Lote 5, o deserto vivo: a tempestade de areia e os achados =================
// A tempestade vem do oeste umas vezes por semana: o céu fica marrom, a vista fecha, o minimapa some na poeira e
// a areia corta quem está no aberto (mais sede, passo mais lento). Atrás de uma pedra grande, de uma casa ou num
// túnel, você fica abrigado. Quando ela passa, a areia mexeu: uma ossada ou um casco velho aparece descoberto.
// G.tormenta = { dia, em (minuto do dia), dur (minutos), avisou, passou }. G.torm = a força agora (0 a 1).
function tempestadeDoDia() {
  const T = G.tormenta;
  if (T && T.dia === G.dia) return;
  const em = Math.round(entre(9.5 * 60, 18 * 60));   // dura de 80 a 150 segundos de verdade, a qualquer hora
  G.tormenta = G.dia > 1 && R() < 0.33 ? { dia: G.dia, em, dur: Math.round(soma(em, entre(80, 150)) - em), avisou: 0, passou: 0 } : null;
}
function forcaTormenta() {
  const T = G.tormenta;
  if (!T || T.dia !== G.dia) return 0;
  const k = (G.min - T.em) / T.dur;
  if (k <= 0 || k >= 1) return 0;
  return clamp(Math.min(k / 0.22, (1 - k) / 0.22, 1), 0, 1);
}
// abrigado: num túnel, dentro de casa ou com algo grande entre você e o vento (que vem do oeste)
const ABRIGA = ['barraco1', 'barraco2', 'barraco3', 'casa_azul', 'casa_branca', 'arca_naves', 'pedra_grande', 'onibus', 'cisterna', 'casa_barro', 'casa_chapa', 'casa_cupula', 'casa_sobrado', 'galpao', 'muro_barro', 'bar_frente', 'bar_fundo', 'caixa_dagua', 'ossada', 'tenda', 'tenda_levar', 'marco_mesa', 'marco_irmas', 'marco_janela', 'marco_dedo', 'portal',
  'paredao', 'paredao2', 'agulha', 'casa_rocha', 'casa_queimada', 'maquina_parada', 'carroca', 'nave', 'barco', 'ferro_velho', 'ferro_velho2', 'farol', 'almirante', 'boca_mina', 'predio_engolido', 'muro_forte', 'muro_branco', 'portao_forte', 'portao_arca', 'pedra_rubra', 'pedra_vento', 'arvore', 'arvore2', 'arvore_mae', 'predio_farmacia', 'predio_hotel', 'predio_bomba'];
let abrigoT = -1, abrigoV = false;
function abrigado() {
  if (eu.sub) return true;
  if (G.t - abrigoT < 0.3 && G.t >= abrigoT) return abrigoV;
  abrigoT = G.t;
  abrigoV = M.coisas.some(c => c.tipo === 'peca' && !c.oculto && !c.chao && (ABRIGA.includes(c.nome) || c.nome && c.nome.startsWith('barraca_')) &&
    (c.caixas ? c.caixas.some(([a, b, w, h]) => c.x + a < eu.x && eu.x - (c.x + a + w) < 230 && eu.y > c.y + b - 50 && eu.y < c.y + b + h + 50)   // peça larga: vale o lado dela
      : c.x < eu.x + 20 && eu.x - c.x < (c.raio || 60) + 170 && Math.abs(eu.y - c.y) < Math.max(70, (c.raio || 60) * 0.7)));
  return abrigoV;
}
// v56: A Tempestade nunca para. Na beira é poeira; perto da Torre não se dá um passo adiante (por enquanto).
const venta = () => { if (eu.sub) return 0; const T = REGIOES[2], d = Math.hypot((eu.x - T.x) / T.rx, (eu.y - T.y) / T.ry); return d > 1 ? 0 : clamp((1 - d) * 3.2, 0, 1) * 0.62 + clamp((2600 - Math.hypot(eu.x - LUGAR.torre.x, eu.y - LUGAR.torre.y)) / 1400, 0, 1) * 0.38; };
function ventoDaTorre(dt) {   // empurra de volta quem insiste
  const d = Math.hypot(eu.x - LUGAR.torre.x, eu.y - LUGAR.torre.y), k = clamp((1500 - d) / 500, 0, 1); if (eu.sub || k <= 0) { if (d > 2400) G.avisou.torre = 0; return; }
  eu.x += (eu.x - LUGAR.torre.x) / (d || 1) * k * 260 * dt; eu.y += (eu.y - LUGAR.torre.y) / (d || 1) * k * 200 * dt;
  if (!G.avisou.torre) { G.avisou.torre = 1; aviso('O vento põe a mão no seu peito e empurra. Não dá para chegar mais perto.', 4); }
}
const noVento = () => G.torm > 0.05 && !abrigado();
const visTorm = () => eu.sub ? 1 : (1 - 0.55 * G.torm) * VER.visao();   // bichos e bandidos também enxergam menos na poeira
function passoTormenta(dt) {
  const T = G.tormenta, f = Math.max(forcaTormenta(), venta()), antes = G.torm || 0; ventoDaTorre(dt);
  G.torm = f;
  if (T && T.dia === G.dia && !T.avisou && G.min < T.em && segundos(T.em) - segundos(G.min) < 25) { T.avisou = 1; IMS.sinal('vespera', 'O horizonte do oeste ficou marrom. Vem tempestade de areia: procure uma pedra grande ou uma casa.', eu, null, null, 5); }
  if (f > 0.3 && antes <= 0.3 && !eu.sub) { if (abrigado()) IMS.sinal('abrigo', 'A areia passa por cima. Aqui atrás você está abrigado.', eu, null, null); else IMS.sinal('areia', 'A areia corta a pele e tapa a vista. Abrigue-se atrás de uma pedra grande ou de uma casa.', eu, 'Cof... cof', raca().maquina ? null : 'tosse', 4); }
  if (f > 0.5) { const ab = abrigado(); if (ab !== G.avisou.abrigo) { G.avisou.abrigo = ab; if (ab && !eu.sub) IMS.sinal('abrigo', 'A areia passa por cima. Aqui atrás você está abrigado.', eu, null, null); } }
  if (T && T.dia === G.dia && !T.passou && G.min >= T.em + T.dur) { T.passou = 1; G.avisou.abrigo = null; areiaMexe(); }
  if (f > 0.2) { for (const p of G.pegadas) p.t += dt * 6 * f; apagaRastros(dt * f * 0.02); }   // o vento apaga as pegadas depressa
  if (!G.areiaTorm) G.areiaTorm = Array.from({ length: 170 }, () => ({ x: R() * 2400, y: R() * 1400, v: entre(700, 1300), c: entre(20, 70), a: entre(0.25, 0.8) }));
  if (f > 0) for (const a of G.areiaTorm) { a.x += a.v * dt; a.y += a.v * 0.16 * dt; if (a.x > 2400) { a.x -= 2400; a.y = R() * 1400; } if (a.y > 1400) a.y -= 1400; }
}
// a poeira por cima de tudo: cor de areia, a vista fecha em volta de você e riscos de areia voando
const TORM_Q = { c: null, g: null, chave: '' };
function desenhaTormenta(ox, oy) {
  const f = G.torm; if (!f || eu.sub) return;
  const sx = eu.x - ox, sy = eu.y - 80 - oy, esc = escuridao(), cor = esc > 0.5 ? '52,36,24' : '138,88,44';
  const ab = abrigado(), vis = (ab ? 420 : 240) + (1 - f) * 900;
  // o céu marrom e a parede de areia em volta: pintados num quadro pequeno (1/4) só quando mudam, e esticados na tela
  const Q = TORM_Q, w = Math.ceil(VW / 4), h = Math.ceil(VH / 4), chave = [Math.round(f * 40), cor, Math.round(vis / 8), Math.round(sx / 4), Math.round(sy / 4), w, h].join();
  if (!Q.c) { Q.c = document.createElement('canvas'); Q.g = Q.c.getContext('2d'); }
  if (Q.chave !== chave) {
    Q.chave = chave; if (Q.c.width !== w || Q.c.height !== h) { Q.c.width = w; Q.c.height = h; }
    const q = Q.g; q.clearRect(0, 0, w, h);
    q.fillStyle = `rgba(${cor},${0.28 * f})`; q.fillRect(0, 0, w, h);
    const gr = q.createRadialGradient(sx / 4, sy / 4, vis * 0.075, sx / 4, sy / 4, vis / 4);
    gr.addColorStop(0, `rgba(${cor},0)`); gr.addColorStop(1, `rgba(${cor},${0.78 * f})`);
    q.fillStyle = gr; q.fillRect(0, 0, w, h);
  }
  const lisa = g.imageSmoothingEnabled; g.imageSmoothingEnabled = true; g.drawImage(Q.c, 0, 0, w * 4, h * 4); g.imageSmoothingEnabled = lisa;
  g.fillStyle = esc > 0.5 ? 'rgba(150,120,90,1)' : 'rgba(236,206,150,1)';
  for (const a of G.areiaTorm || []) {
    const x = Math.round((a.x - ox * 0.6) % 2400 + 2400) % 2400 - 200, y = Math.round((a.y - oy * 0.6) % 1400 + 1400) % 1400 - 100;
    g.globalAlpha = a.a * f * 0.85;   // no zoom mais longe a tela passa do tamanho da nuvem: ela se repete
    for (let X = x; X < VW; X += 2400) for (let Y = y; Y < VH; Y += 1400) if (X >= -80) { g.fillRect(X, Y, Math.round(a.c), 2); g.fillRect(X + 12, Y + 3, Math.round(a.c * 0.5), 1); }
  }
  g.globalAlpha = 1;
}

// ---------- achados: o que a areia esconde e mostra ----------
// G.achados = [{ id, tipo, x, y, dia, marcado? }]. tipo: mochila (de quem não chegou), garrafa (com bilhete),
// cofre (enterrado: só aparece de perto ou no mapa de garimpeiro, e precisa de picareta), ossada e casco (a tempestade descobre)
const ACH = {
  mochila: { nome: 'a mochila de quem não chegou', dica: 'Revirar a mochila esquecida', dur: 1.6 },
  garrafa: { nome: 'uma garrafa meio enterrada', dica: 'Pegar a garrafa', dur: 0.8 },
  cofre: { nome: 'um cofre enterrado', dica: 'Cavar o cofre enterrado', dur: 3.2 },
  ossada: { nome: 'uma ossada que a areia descobriu', dica: 'Revirar a ossada', dur: 1.8 },
  casco: { nome: 'o casco de um barco de areia', dica: 'Revirar o casco velho', dur: 2.4 },
  monte: { nome: 'terra mexida', dica: 'Cavar a terra mexida', dur: 3 },   // v66: só com a pá
};
const BILHETES = [
  '"Se alguém achar isto: a água do Poço Velho é boa. A do Posto 7 tem gosto de ferro, mas não mata." Sem assinatura.',
  '"Dia 12. O camelo morreu. Dia 13. O Tião morreu. Dia 14. Estou vendo uma torre. Acho que é a Ferrugem. Acho."',
  '"Minha filha, se este papel chegar ao Ponto Final, diga à Tonha que eu paguei a conta. Paguei sim."',
  '"Os Escamados não sentem calor. Mentira. Sentem. Só não reclamam."',
  '"A segunda lua estava cheia e as hienas riram a noite toda. Não durmo mais no aberto."',
  '"Enterrei o que sobrou do soldo da Arca a sete passos do ferro torto. Volto quando a poeira baixar."',
  '"O rádio do ônibus chiou sozinho de madrugada. Uma voz contava números. Não volto mais lá."',
  '"Quem anda de noite com lampião é visto de longe. Quem anda sem, é comido de perto. Escolha."',
  '"Vi uma caravana de lampiões andando no horizonte. Corri atrás até o sol nascer. Não havia caravana."',
];
const pixArte = (w, h, k, desenho) => { const c = document.createElement('canvas'); c.width = w * k; c.height = h * k; const gg = c.getContext('2d'); desenho((x, y, ww, hh, cor) => { gg.fillStyle = cor; gg.fillRect(x * k, y * k, ww * k, hh * k); }); return c; };
const ACH_IMG = {};
const ACH_DES = {
  mochila: () => pixArte(18, 12, 3, r => { r(0, 9, 18, 3, '#c9ad7c'); r(3, 3, 12, 7, '#5e3e22'); r(4, 2, 10, 2, '#4a2e18'); r(4, 4, 10, 1, '#7a5432'); r(8, 6, 2, 2, '#c8a060'); r(2, 7, 2, 3, '#4a2e18'); r(1, 10, 16, 1, '#dcc496'); }),
  garrafa: () => pixArte(12, 10, 3, r => { r(0, 7, 12, 3, '#c9ad7c'); r(2, 4, 7, 4, '#3e6a5a'); r(9, 5, 2, 2, '#2e4e42'); r(3, 4, 4, 1, '#9ad0b8'); r(4, 5, 3, 2, '#e8dcc0'); r(1, 8, 10, 1, '#dcc496'); }),
  cofre: () => pixArte(16, 9, 3, r => { r(0, 5, 16, 4, '#c9ad7c'); r(3, 2, 10, 4, '#4a4440'); r(3, 2, 10, 1, '#6e6862'); r(7, 3, 2, 2, '#c8a040'); r(2, 6, 12, 1, '#b89a6a'); }),
  ossada: () => pixArte(26, 12, 4, r => { r(0, 9, 26, 3, '#c9ad7c'); r(3, 6, 6, 4, '#e8e0cc'); r(4, 7, 1, 1, '#3a3028'); r(6, 7, 1, 1, '#3a3028'); for (let i = 0; i < 5; i++) { r(11 + i * 3, 5, 1, 5, '#ddd4bc'); } r(10, 8, 15, 1, '#e8e0cc'); r(1, 10, 24, 1, '#dcc496'); }),
  casco: () => pixArte(52, 26, 5, r => {   // casco de barco de areia, tombado e meio enterrado, com o mastro quebrado e um trapo de vela
    r(0, 21, 52, 5, '#c9ad7c');
    for (let i = 0; i < 44; i++) { const x = 4 + i, curva = Math.round(Math.pow((i - 22) / 22, 2) * 6); r(x, 10 + curva, 1, 12 - curva, i % 6 === 0 ? '#3e2614' : '#5e3e22'); r(x, 10 + curva, 1, 1, '#8a6238'); }
    for (let i = 0; i < 7; i++) r(8 + i * 6, 13, 1, 8, '#4a2e18');
    r(10, 9, 32, 2, '#7a5636'); r(30, 1, 2, 10, '#6a4a2c'); r(32, 2, 9, 1, '#6a4a2c'); r(33, 3, 7, 5, '#b8a888'); r(34, 4, 5, 3, '#cdbf9e'); r(37, 8, 2, 1, '#b8a888');
    r(2, 22, 48, 1, '#dcc496'); r(14, 19, 4, 2, '#e0caa0'); r(36, 20, 5, 1, '#e0caa0'); }),
};
ACH_DES.monte = () => monteDeTerra(pixArte, true);
function imgAchado(t) { return ACH_IMG[t] || (ACH_IMG[t] = ACH_DES[t]()); }
// um lugar aberto no deserto, longe dos lugares com nome, das casas e dos túneis
function lugarAberto(perto = null, min = 0, max = 0) {
  for (let i = 0; i < 60; i++) {
    let x, y;
    if (perto) { const a = R() * 6.283, d = entre(min, max); x = perto.x + Math.cos(a) * d; y = perto.y + Math.sin(a) * d * 0.7; }
    else if (R() < 0.3) { x = entre(1200, VW0 - 1200); y = entre(1200, VH0 - 1200); }   // o deserto do começo tem mais coisa por passo do que o resto
    else { x = entre(1200, MW - 1200); y = entre(1200, MH - 1200); }
    if (x < 600 || y < 600 || x > MW - 600 || y > MH - 600 || dentroTunel(x, y, 400)) continue;
    if (Object.values(LUGAR).some(l => Math.hypot(l.x - x, l.y - y) < 900)) continue;
    if (M.coisas.some(c => c.tipo === 'peca' && !c.chao && Math.hypot(c.x - x, c.y - y) < (c.raio || 30) + 90)) continue;
    if (M.terras.barra(x, y)) continue;
    return { x: Math.round(x), y: Math.round(y) };
  }
  return null;
}
let achadoN = 0;
function poeAchado(tipo, p) { if (!p) return null; const a = { id: ++achadoN, tipo, x: p.x, y: p.y, dia: G.dia }; G.achados.push(a); return a; }
function semeiaAchados() {
  G.achados = [];
  for (let i = 0; i < 34; i++) poeAchado('mochila', lugarAberto());
  for (let i = 0; i < 34; i++) poeAchado('garrafa', lugarAberto());
  for (let i = 0; i < 28; i++) poeAchado('cofre', lugarAberto());
}
// todo dia: o deserto repõe um achado ou outro, longe de você
const ondeAcha = () => !eu.sub && R() < 0.5 && lugarAberto(eu, 1800, 6500) || lugarAberto();   // metade no caminho de quem viaja, fora da vista
function repoeAchados() {
  if (!G.achados) semeiaAchados();
  const n = t => G.achados.filter(a => a.tipo === t).length;
  for (const t of ['mochila', 'garrafa']) for (let i = 0; i < 3; i++) if (n(t) < 40 && R() < 0.5) poeAchado(t, ondeAcha());
  for (let i = 0; i < 2; i++) if (n('cofre') < 28 && R() < 0.3) poeAchado('cofre', ondeAcha());
  for (let i = 0; i < 3; i++) if (n('monte') < 14 && R() < 0.6) poeAchado('monte', ondeAcha());
}
// depois da tempestade: a areia mexeu. Descobre uma ossada ou um casco perto de você, e às vezes cobre um achado velho
function areiaMexe() {
  DUN.vento(); UTI.vento();
  const tipo = R() < 0.4 ? 'casco' : 'ossada', a = poeAchado(tipo, lugarAberto(eu, 700, 2200));
  const longe = G.achados.filter(o => (o.tipo === 'ossada' || o.tipo === 'casco') && o !== a && dist(o, eu) > 3000);
  if (longe.length && R() < 0.6) G.achados.splice(G.achados.indexOf(longe[0]), 1);
  if (a && !eu.sub) IMS.sinal('mexeu', 'A areia mexeu. Não muito longe daqui, agora dá para ver ' + ACH[tipo].nome + '.', eu, null, 'revoada', 5);
  if (a) { if (!DUN.semMapa() && !VAZ.semMapa()) descobre(G.visto, a.x, a.y, 260); for (let i = 0; i < 12; i++) G.brilhos.push({ x: a.x + entre(-40, 40), y: a.y - entre(5, 40), t: 0, v: entre(0.5, 1.2) }); }
}
const cofreVisivel = a => a.tipo !== 'cofre' || a.marcado || dist(a, eu) < 260;
function achadosPerto() {
  const l = [];
  for (const a of G.achados || []) if (!eu.sub && cofreVisivel(a) && Math.abs(a.x - eu.x) < 400 && Math.abs(a.y - eu.y) < 300) l.push({ x: a.x, y: a.y, usa: 'achado', a, alcance: 100 });
  return l;
}
function abreAchado(a) {
  const corpo = eu.corpo, got = [], i = G.achados.indexOf(a);
  if (i >= 0) G.achados.splice(i, 1);
  const da = (id, q = 1, txt) => { const s = guarda(corpo.grade, id, q); if (s) largaChao(id, s); got.push(txt || (id === 'sucata' ? (q > 2 ? 'um bom punhado de sucata' : q > 1 ? 'dois pedaços de sucata' : 'um pedaço de sucata') : ITENS[id].nome.toLowerCase())); };
  const cunhas = q => { corpo.cunhas += q; got.push(q >= 40 ? 'um bom tanto de cunhas' : q >= 12 ? 'umas cunhas' : 'umas poucas cunhas'); };
  const arma = (base, rar) => { const it = sorteia(base, rar); if (guardaIt(corpo.grade, it) > 0) largaChao(it.id, 1, it); got.push(nomeIt(it).toLowerCase()); };
  let texto = '';
  if (a.tipo === 'mochila') {
    cunhas(Math.round(entre(4, 22)));
    const op = ['pao', 'trapos', 'tamaras', 'trapos', 'pao'];
    da(op[Math.floor(R() * op.length)]); if (R() < 0.5) da('flecha', 3, 'umas flechas');
    if (R() < 0.25) da('mapaRabisco'); if (R() < 0.15) arma('faca', 2);
    if (R() < 0.5) texto = 'Dentro, um bilhete: ' + SEG.bilhete(a.x, a.y, () => BILHETES[Math.floor(R() * BILHETES.length)]);
  } else if (a.tipo === 'garrafa') {
    texto = 'Dentro da garrafa, um bilhete enrolado: ' + SEG.bilhete(a.x, a.y, () => BILHETES[Math.floor(R() * BILHETES.length)]);
    if (R() < 0.35) { da('mapaRabisco', 1, 'um mapa rabiscado no verso'); }
    else got.push('o bilhete');
  } else if (a.rico) {   // v73: o do mapa de tesouro
    cunhas(Math.round(entre(190, 340))); arma(['espada', 'sabre', 'lanca', 'maca', 'arcoLongo', 'besta'][Math.floor(R() * 6)], 3); da('ferroArca', 2, 'dois lingotes da Arca (contrabando)');
    if (R() < 0.6) da(['bronze', 'vidroRaio', 'madreperola'][Math.floor(R() * 3)], 2);
    texto = 'Em cima de tudo, uma folha: "Se foi você que achou, então eu não voltei. Gaste."';
  } else if (a.tipo === 'cofre') {
    cunhas(Math.round(entre(30, 85)));
    if (R() < 0.4) da('ferroArca', 1, 'um lingote da Arca (contrabando)');
    if (R() < 0.3) arma(['espada', 'sabre', 'lanca', 'maca'][Math.floor(R() * 4)], 2);
  } else if (a.tipo === 'monte') {   // o que alguém enterrou e não voltou para buscar
    const r = R(); if (r < 0.12) got.push('nada: só areia, até o fundo'); else { cunhas(Math.round(entre(14, 55))); if (R() < 0.35) da(['mapaRabisco', 'trapos', 'oleo', 'bronze'][Math.floor(R() * 4)]); if (R() < 0.18) arma(['furador', 'faca', 'sabre'][Math.floor(R() * 3)], 1); }
  } else if (a.tipo === 'ossada') {
    da('sucata', 1 + (R() < 0.5 ? 1 : 0)); if (R() < 0.5) cunhas(Math.round(entre(2, 12))); if (R() < 0.3) da('trapos');
    if (R() < 0.15) arma(['faca', 'espada', 'lanca'][Math.floor(R() * 3)], 1); else if (R() < 0.12) da('funda');
  } else if (a.tipo === 'casco') {
    da('sucata', 2 + Math.floor(R() * 3)); if (R() < 0.6) cunhas(Math.round(entre(8, 40))); if (R() < 0.3) da('ferroArca', 1, 'um lingote da Arca (contrabando)');
    if (R() < 0.25) arma(['sabre', 'maca', 'arcoLongo'][Math.floor(R() * 3)], 2);
    texto = R() < 0.5 ? 'Na proa, letras gastas: "BARCA DO SAL — 3". Barcos andavam aqui, um dia.' : '';
  }
  som.achou();
  aviso('Você acha ' + (got.length ? got.join(', ') : 'nada que preste') + '.', 3.5);
  if (texto) setTimeout(() => aviso(texto, 6), 1800);
  for (let k = 0; k < 10; k++) G.brilhos.push({ x: a.x + entre(-30, 30), y: a.y - entre(5, 40), t: 0, v: entre(0.4, 0.8) });
}
function desenhaAchado(a) {
  const im = imgAchado(a.tipo), x = Math.round(a.x - im.width / 2), y = Math.round(a.y - im.height + 6);
  if (a.tipo === 'cofre' && !a.marcado) { const d = dist(a, eu); g.globalAlpha = clamp((260 - d) / 120, 0, 1); }
  g.drawImage(im, x, y); g.globalAlpha = 1;
  if (escuridao() < 0.5 && a.tipo !== 'cofre' && Math.sin(G.t * 2.3 + a.x * 0.01) > 0.93) G.brilhos.push({ x: a.x + entre(-12, 12), y: a.y - entre(8, 26), t: 0, v: 0.5 });
}

// ---------- Lote 5c: o que acontece sem você ----------
// Tocas: cada bando de hienas tem uma toca (buraco na areia com ossos) onde ele mora. Todo amanhecer, uma trilha de
// pegadas de bicho sai de longe e termina na toca (a caçada da noite voltando para casa). G.trilhas = [{ pts:[[x,y,lado]], t0, toca }].
// Cenas: de vez em quando, longe de você, bandidos e hienas brigaram. Sobra o que você acharia: corpos (G.carcacas),
// manchas de sangue, a arma de alguém na areia, e as pegadas da hiena que sobrou indo para a toca. G.cenas = [{ x, y, manchas, dia, visto }].
// Nada disso vai no save (as carcaças e a arma vão, como sempre).
let TOCAS = null;
function tocas() {
  if (TOCAS) return TOCAS;
  const por = {};
  for (const f of FERAS) if (f.fera === 'hiena' && f.bando != null) (por[f.bando] = por[f.bando] || []).push(f.casa);
  TOCAS = Object.entries(por).map(([b, cs]) => ({ bando: +b, x: Math.round(cs.reduce((s, c) => s + c.x, 0) / cs.length), y: Math.round(cs.reduce((s, c) => s + c.y, 0) / cs.length) - 70 }));
  return TOCAS;
}
function trilhaAte(de, toca, t0) {   // pegadas de bicho de "de" até a toca, com o zigue-zague de quem fareja
  const pts = [], d = dist(de, toca), n = Math.max(8, Math.round(d / 24));
  let ox = 0;
  for (let i = 0; i < n; i++) {
    const k = i / n; ox = clamp(ox + entre(-9, 9), -60, 60);
    const nx = -(toca.y - de.y) / d, ny = (toca.x - de.x) / d, amortece = 1 - k;
    pts.push([Math.round(de.x + (toca.x - de.x) * k + nx * ox * amortece), Math.round(de.y + (toca.y - de.y) * k + ny * ox * amortece)]);
  }
  (G.trilhas = G.trilhas || []).push({ pts, t0, toca, x0: Math.min(de.x, toca.x) - 80, x1: Math.max(de.x, toca.x) + 80, y0: Math.min(de.y, toca.y) - 80, y1: Math.max(de.y, toca.y) + 80 });
  if (G.trilhas.length > 14) G.trilhas.shift();
}
function trilhasDoDia() {
  G.trilhas = (G.trilhas || []).filter(t => agoraDia() - t.t0 < 1);
  for (const t of tocas()) {
    if (R() < 0.35) continue;
    const a = R() * 6.283, L = entre(1000, 1700);
    const de = { x: clamp(t.x + Math.cos(a) * L, 500, MW - 500), y: clamp(t.y + Math.sin(a) * L * 0.7, 500, MH - 500) };
    trilhaAte(de, t, agoraDia() - entre(0, 0.15));
  }
}
function cenaDeBriga(perto = eu, forca = false) {
  if (!forca && (G.dia < 2 || R() > 0.55)) return null;
  const p = lugarAberto(perto, 1400, 3200); if (!p) return null;
  const gente = bandidos.filter(b => !['cascos', 'escolta', 'estrada', 'patrulha', 'pedagio', 'covil', 'quartel', 'arca', 'serra'].includes(b.grupo)), b = gente[Math.floor(R() * gente.length)], t0 = agoraDia() - entre(0.15, 0.4);
  deixaCarcaca({ x: p.x, y: p.y, folha: 'bandido', corpo: b.corpo }, t0);
  const nh = R() < 0.5 ? 1 : 2;
  for (let k = 0; k < nh; k++) deixaCarcaca({ x: p.x + entre(60, 130) * (k ? -1 : 1), y: p.y + entre(-40, 50), folha: 'hiena', fera: 'hiena' }, t0);
  const manchas = [];
  for (let k = 0; k < 26; k++) { const a = R() * 6.283, r = Math.pow(R(), 0.7) * 120; manchas.push([Math.round(p.x + Math.cos(a) * r), Math.round(p.y + Math.sin(a) * r * 0.5), 1 + (R() * 3 | 0)]); }
  const arma = ['faca', 'porrete', 'faca', 'lanca'][Math.floor(R() * 4)];
  largaChao(arma, 1, novoItem(arma), p.x + entre(-50, 50), p.y + entre(20, 50));
  const toca = tocas().slice().sort((a, c) => dist(a, p) - dist(c, p))[0];
  if (toca && dist(toca, p) < 4500) trilhaAte({ x: p.x + 40, y: p.y + 20 }, toca, t0);
  const c = { x: p.x, y: p.y, manchas, dia: G.dia, visto: false, nh };
  (G.cenas = G.cenas || []).push(c); if (G.cenas.length > 6) G.cenas.shift();
  return c;
}
function passoSemVoce(dt) {
  G.semVoceT = (G.semVoceT || 0) - dt; if (G.semVoceT > 0 || eu.sub) return;
  G.semVoceT = 0.4;
  G.cenas = (G.cenas || []).filter(c => G.dia - c.dia < 4);
  let viu = false;   // a briga tem a vez: pegadas e toca esperam o próximo passo
  for (const c of G.cenas) if (!c.visto && dist(c, eu) < 330) { c.visto = true; viu = true; aviso(c.nh > 1 ? 'Teve briga aqui. Um bandido e as hienas que o pegaram, todos no chão. Uma delas foi embora mancando.' : 'Teve briga aqui. Um bandido e a hiena que o pegou, os dois no chão. Outra foi embora mancando, dá para ver as pegadas.', 5); }
  if (viu || (aviso.ate || 0) - performance.now() > 1500) return;
  for (const t of tocas()) if (dist(t, eu) < 260 && G.avisou.toca !== G.dia + ':' + t.bando) { G.avisou.toca = G.dia + ':' + t.bando; if (!G.avisou.toca1) { G.avisou.toca1 = 1; aviso('Uma toca de hiena. O cheiro de bicho é forte, e tem osso roído na boca do buraco.', 4); } }
  if (!G.avisou['trilha' + G.dia]) for (const t of G.trilhas || []) {
    if (agoraDia() - t.t0 > 1 || eu.x < t.x0 || eu.x > t.x1 || eu.y < t.y0 || eu.y > t.y1) continue;
    if (t.pts.some(([x, y]) => Math.abs(x - eu.x) < 70 && Math.abs(y - eu.y) < 50)) { G.avisou['trilha' + G.dia] = 1; aviso('Pegadas de hiena, frescas. Seguindo, devem dar na toca.', 3.5); break; }
  }
}
function desenhaSemVoce(visivel) {   // camada do chão: manchas das brigas, trilhas de bicho e as tocas
  if (eu.sub) return;
  for (const c of G.cenas || []) {
    if (!visivel({ x: c.x, y: c.y, raio: 160 })) continue;
    const a = clamp(1 - (agoraDia() - c.dia - 0.4) / 3, 0.25, 1);
    g.globalAlpha = 0.8 * a;
    for (const [x, y, t] of c.manchas) { g.fillStyle = t > 2 ? '#5a2014' : '#6e2416'; g.fillRect(x, y, t + 2, t); }
    g.globalAlpha = 1;
  }
  const agora = agoraDia();
  for (const t of G.trilhas || []) {
    const idade = agora - t.t0; if (idade > 1 || idade < 0 && false) continue;
    g.globalAlpha = 0.45 * (1 - Math.max(0, idade)); g.fillStyle = '#7f603c';
    for (let i = 0; i < t.pts.length; i++) {
      const [x, y] = t.pts[i]; if (!visivel({ x, y, raio: 10 })) continue;
      const s = i % 2 ? 4 : -4;
      g.fillRect(x - 2, y + s, 2, 2); g.fillRect(x + 1, y + s - 1, 2, 2); g.fillRect(x - 1, y + s - 3, 3, 2);
    }
  }
  g.globalAlpha = 1;
  for (const t of tocas()) {
    if (!visivel({ x: t.x, y: t.y, raio: 70 })) continue;
    const x = t.x, y = t.y;
    g.fillStyle = 'rgba(120,88,52,.55)'; g.beginPath(); g.ellipse(x, y + 4, 54, 20, 0, 0, 6.283); g.fill();   // o monte de areia cavada
    g.fillStyle = '#2a1d12'; g.beginPath(); g.ellipse(x, y, 26, 11, 0, 0, 6.283); g.fill();                    // a boca do buraco
    g.fillStyle = '#140d08'; g.beginPath(); g.ellipse(x, y + 1, 18, 7, 0, 0, 6.283); g.fill();
    g.fillStyle = '#cfc2a4';
    for (const [dx, dy, w] of [[-40, 10, 7], [34, 14, 9], [42, 4, 4], [-30, 20, 5], [12, 22, 6]]) { g.fillRect(x + dx, y + dy, w, 2); g.fillRect(x + dx - 1, y + dy - 1, 2, 4); g.fillRect(x + dx + w - 1, y + dy - 1, 2, 4); }
  }
}
// ---------- Lote 5d: detalhes pequenos (duas luas, olhos no escuro, uivo, miragem, pássaros) ----------
// Duas luas: a Lua Grande dá a volta em 12 dias e a Lua Menina em 6. Uma vez a cada 12 dias as duas nascem cheias
// (dia 7, 19, 31...): a noite fica mais clara, as hienas uivam mais, enxergam mais longe e vão mais longe de casa.
const LUAS = [{ nome: 'Lua Grande', per: 12, off: 11, r: 6 }, { nome: 'Lua Menina', per: 6, off: 2, r: 4 }];
const faseLua = (l, d = G.dia) => ((d + l.off) % l.per) / l.per;            // 0 nova, 0.5 cheia
const brilhoLua = (l, d = G.dia) => (1 - Math.cos(faseLua(l, d) * 6.283)) / 2;
const duasCheias = (d = G.dia) => LUAS.every(l => brilhoLua(l, d) > 0.98);
const noiteBrava = () => duasCheias() && escuridao() > 0.5 && !eu.sub;
const luar = () => (brilhoLua(LUAS[0]) * 0.65 + brilhoLua(LUAS[1]) * 0.35);
function desenhaLuas(cx, cy, sx, sy) {   // no relógio do HUD, de noite: as duas, com a fase de cada uma
  LUAS.forEach((l, i) => {
    const x = Math.round(sx + (i ? -16 : 0)), y = Math.round(sy + (i ? 9 : 0)), r = l.r, f = faseLua(l);
    g.fillStyle = 'rgba(40,44,70,.85)'; g.beginPath(); g.arc(x, y, r, 0, 6.283); g.fill();
    g.fillStyle = i ? '#f0d8c0' : '#e8e4d8';
    g.save(); g.beginPath(); g.arc(x, y, r, 0, 6.283); g.clip();
    const b = brilhoLua(l), lado = f < 0.5 ? 1 : -1;   // crescente acende pela direita, minguante apaga pela direita
    g.beginPath(); g.ellipse(x, y, r, r, 0, 0, 6.283); g.fill();
    g.fillStyle = 'rgba(30,34,60,.92)'; g.beginPath(); g.ellipse(x - lado * r * 2 * b, y, r, r, 0, 0, 6.283); g.fill();
    g.restore();
  });
}
// olhos que brilham no escuro: o bicho fora da luz, de frente para você
function desenhaOlhos(ox, oy) {
  const esc = escuridao(); if (esc < 0.45 || eu.sub) return;
  const L = luzes();
  for (const f of FERAS) {
    if (f.oculto || f.caido || f.morto || f === CAO || f.fera === 'couraca') continue;
    const d = dist(f, eu); if (d < 200 || d > 1100) continue;
    if (L.some(z => Math.hypot(z.x - f.x, z.y - f.y) < z.r * 0.4)) continue;
    const pisca = Math.sin(G.t * 0.9 + f.x * 0.013) > 0.93; if (pisca) continue;
    const F = FOLHA[f.folha]; if (!F) continue;
    const ang = Math.atan2(eu.y - f.y, eu.x - f.x), fx = Math.cos(ang), olha = f.ia === 'luta' || f.ia === 'ronda';
    if (!olha) continue;
    const x = Math.round(f.x - ox + fx * F.ox * 0.45), y = Math.round(f.y - oy - F.oy * 0.55), a = Math.min(1, (esc - 0.45) * 2.5) * (f.ia === 'luta' ? 1 : 0.75);
    g.globalAlpha = a * 0.35; g.fillStyle = '#ffe070'; g.fillRect(x - 6, y - 2, 13, 5);
    g.globalAlpha = a; g.fillStyle = f.fera === 'raposa' ? '#c8ff90' : '#fff2a0';
    g.fillRect(x - 4, y, 3, 2); g.fillRect(x + 2, y, 3, 2);
  }
  g.globalAlpha = 1;
}
function passoNoite(dt) {
  const esc = escuridao(), h = hora();
  if (!eu.sub && h >= 18 && h < 20 && duasCheias() && G.avisou.duasLuas !== G.dia) { G.avisou.duasLuas = G.dia; aviso('As duas luas nasceram cheias. Dizem que, numa noite dessas, bicho nenhum dorme.', 5); }
  if (esc < 0.5 || eu.sub) return;
  G.uivoT = (G.uivoT == null ? entre(8, 20) : G.uivoT) - dt;
  if (G.uivoT > 0) return;
  G.uivoT = noiteBrava() ? entre(9, 18) : entre(28, 60);
  const h1 = FERAS.filter(f => f.fera === 'hiena' && !f.caido && !f.morto && !f.oculto && dist(f, eu) < 3200).sort((a, b) => dist(a, eu) - dist(b, eu))[0];
  if (h1) { som.em(h1.x).uivo(clamp(1.6 - dist(h1, eu) / 2400, 0.4, 1.3)); if (!G.avisou.uivo) { G.avisou.uivo = 1; aviso('Um uivo comprido, lá longe. Hiena.', 3); } }
}
// miragem: no sol do meio-dia, um oásis aparece longe, treme, e some quando você chega perto
function passoMiragem(dt) {
  const h = hora(), M2 = G.miragem;
  if (M2) {
    const d = dist(M2, eu);
    M2.a = d > 330 ? Math.min(1, M2.a + dt * 0.5) : Math.max(0, M2.a - dt * 1.6);
    if (M2.a <= 0 && d <= 330) { G.miragem = null; G.miragemT = G.t + entre(60, 140); if (!G.avisou.miragem) { G.avisou.miragem = 1; aviso('Água! ... Não. Era o calor fazendo a areia tremer.', 4); } }
    else if (d > 1400 || h < 10.5 || h >= 15.5 || eu.sub || G.torm > 0.2) G.miragem = null;
    return;
  }
  if (h < 11 || h >= 15 || eu.sub || G.torm > 0.05 || G.t < (G.miragemT || 0)) return;
  const br = noBrancoVivo(eu);   // v53: no branco, a miragem vem mais
  G.miragemT = G.t + (br ? 9 : 20);
  if (R() > (br ? 0.6 : 0.35)) return;
  // na beira da tela, de lado (de longe a areia treme; chegando perto, some)
  const x = Math.round(eu.x + (R() < 0.5 ? -1 : 1) * entre(380, 440)), y = Math.round(eu.y + entre(-150, 120));
  if (dentroTunel(x, y, 300) || M.coisas.some(c => c.tipo === 'peca' && !c.chao && Math.hypot(c.x - x, c.y - y) < (c.raio || 30) + 160)) return;
  if (Object.values(LUGAR).some(l => Math.hypot(l.x - x, l.y - y) < 700)) return;
  G.miragem = { x, y, a: 0 };
}
function desenhaMiragem(ox, oy) {
  const M2 = G.miragem; if (!M2 || M2.a <= 0) return;
  const x = M2.x - ox, y = M2.y - oy; if (x < -300 || x > VW + 300 || y < -200 || y > VH + 200) return;
  g.save(); g.globalAlpha = 0.55 * M2.a;
  for (let i = 0; i < 9; i++) {   // faixas de "água" que tremem
    const w = 220 - Math.abs(i - 4) * 34, yy = Math.round(y - 18 + i * 5), dx = Math.round(Math.sin(G.t * 3 + i * 1.3) * 6);
    g.fillStyle = i % 2 ? 'rgba(150,196,214,.8)' : 'rgba(196,226,232,.75)'; g.fillRect(Math.round(x - w / 2 + dx), yy, w, 3);
  }
  g.fillStyle = 'rgba(60,70,60,.5)';   // palmeiras borradas, de pé e refletidas
  for (const [px, ph] of [[-60, 70], [-38, 52], [52, 64]]) {
    const xx = Math.round(x + px + Math.sin(G.t * 2 + px) * 2);
    const topo = Math.round(y - 22 - ph);
    for (let k = 0; k < ph; k += 3) g.fillRect(xx + Math.round(Math.sin(k / ph * 1.6) * 5), topo + k, 3, 3);   // o tronco, curvo
    for (const ang of [-2.6, -2.0, -1.3, -0.5, 0.2, 0.7]) for (let k = 0; k < 9; k++) g.fillRect(Math.round(xx + 1 + Math.cos(ang) * k * 2.4), Math.round(topo + Math.sin(ang) * k * 1.2 + k * k * 0.12), 3, 2);   // as folhas caídas
    g.globalAlpha = 0.18 * M2.a; g.fillRect(xx, Math.round(y + 20), 3, Math.round(ph * 0.45)); g.globalAlpha = 0.55 * M2.a;
  }
  g.restore();
}
// pássaros: um bando pequeno ciscando no chão de dia; se você chega perto (ou corre), saem voando
function passoAves(dt) {
  G.aves = (G.aves || []).filter(b => b.voa < 3.5 && dist(b, eu) < 1800);
  for (const b of G.aves) {
    if (!b.voa) {
      const lim = eu.agachado ? 80 : eu.correndo ? 320 : 180;
      if (dist(b, eu) < lim || [...bandidos, ...FERAS].some(o => !o.caido && !o.oculto && o.ia === 'luta' && dist(o, b) < 260)) {
        b.voa = 0.001; b.ux = Math.sign(b.x - eu.x || 1); if (naTela(b)) som.em(b.x).revoada();
      }
    } else b.voa += dt;
  }
  if (G.aves.length >= 3 || eu.sub || escuridao() > 0.3 || G.torm > 0.1) return;
  G.avesT = (G.avesT || 0) - dt; if (G.avesT > 0) return;
  G.avesT = entre(6, 14);
  const a = R() * 6.283, d = entre(650, 1000), x = eu.x + Math.cos(a) * d, y = eu.y + Math.sin(a) * d * 0.7;
  if (x < 400 || y < 400 || x > MW - 400 || y > MH - 400 || dentroTunel(x, y, 200)) return;
  const n = 3 + (R() * 4 | 0);
  G.aves.push({ x, y, voa: 0, ux: 1, p: Array.from({ length: n }, () => [entre(-40, 40), entre(-18, 18), R() * 6]) });
}
function desenhaAves(ox, oy) {
  for (const b of G.aves || []) {
    for (const [dx, dy, ph] of b.p) {
      let x = b.x + dx - ox, y = b.y + dy - oy;
      if (x < -60 || x > VW + 60 || y < -300 || y > VH + 60) continue;
      g.fillStyle = '#4a3624';
      if (!b.voa) {   // ciscando: a cabeça sobe e desce
        const bica = Math.sin(G.t * 3 + ph) > 0.6 ? 1 : 0;
        g.fillStyle = 'rgba(40,28,16,.18)'; g.fillRect(Math.round(x) - 3, Math.round(y) + 1, 7, 2);
        g.fillStyle = '#5a4028'; g.fillRect(Math.round(x) - 3, Math.round(y) - 4, 6, 4); g.fillStyle = '#3a2818'; g.fillRect(Math.round(x) + 2, Math.round(y) - 6 + bica * 2, 3, 3);
      } else {
        const t = b.voa, sobe = t * t * 60 + t * 140, asa = Math.sin(G.t * 26 + ph) > 0 ? 3 : -1;
        x += b.ux * (t * 220 + ph * 6); y -= sobe;
        g.globalAlpha = clamp(3.5 - t, 0, 1);
        g.fillStyle = '#3a2818'; g.fillRect(Math.round(x) - 2, Math.round(y) - 1, 5, 3);
        g.fillRect(Math.round(x) - 7, Math.round(y) - asa, 5, 2); g.fillRect(Math.round(x) + 3, Math.round(y) - asa, 5, 2);
        g.globalAlpha = 1;
      }
    }
  }
}
// ---------- jogador ----------
// troca a arma da mão pela segunda arma (a das costas) com um botão
function trocaArma() {
  const c = eu.corpo;
  if (eu.estado !== 'livre' || eu.puxando) return;
  if (c.eq.arma2 && MEMB.naoUsa(eu, c.eq.arma2)) { som.nao(); aviso(MEMB.naoUsa(eu, c.eq.arma2), 2.5); return; }
  if (!c.eq.arma2) { som.nao(); aviso(c.eq.arma1 ? 'Sem segunda arma nas costas. Ponha uma no lugar "Segunda arma" da mochila.' : 'Nenhuma arma para trocar.', 2.5); return; }
  if (c.eq.arma2.id === 'escudo') { som.nao(); aviso('O escudo já está no outro braço.', 1.8); return; }
  [c.eq.arma1, c.eq.arma2] = [c.eq.arma2, c.eq.arma1];
  som.menu(); aviso('Na mão: ' + nomeIt(c.eq.arma1).toLowerCase() + '.', 1.5);
}
// quem dá para mirar: gente e bicho (26/12/2026: antes só gente travava)
const miraveis = () => [...bandidos.filter(b => !b.caido && !b.oculto && !protegido(b)), ...ferasBravas()].filter(o => !!o.sub === !!eu.sub);
const alcMira = () => { const a = armaDe(eu); return a.classe === 'arco' && !a.tiro ? a.mira || 950 : a.tiro ? Math.max(620, a.alc * 1.4) : 620; };   // trava até onde a arma alcança
const naVista = o => o.x > cam.x + 10 && o.x < cam.x + VW - 10 && o.y > cam.y + 20 && o.y - 60 < cam.y + VH;
const noCursor = o => { const alt = o.fera ? 45 : 80, x = E.mouse.x + cam.x - o.x, y = E.mouse.y + cam.y - (o.y - alt); return Math.abs(x) < (o.raio || 20) + 34 && Math.abs(y) < alt + 30 ? Math.hypot(x, y) : 1e9; };
function alvoMaisPerto() {
  let melhor = null, md = 1e9; const alc = alcMira();
  for (const b of miraveis()) {
    const d = dist(b, eu); if (d > alc || !naVista(b)) continue;
    const olha = ((b.x - eu.x) * Math.sin(eu.ang) + (b.y - eu.y) * 1.6 * Math.cos(eu.ang)) / Math.max(d, 1);
    const nota = !E.usaPad && noCursor(b) < 1e9 ? noCursor(b) - 1e4 : d * (1.4 - olha * 0.6);   // com o mouse em cima de alguém, é ele
    if (nota < md) { md = nota; melhor = b; }
  }
  return melhor;
}
// sem travar: quem está debaixo do mouse, ou (no controle) quem está quase na linha do tiro
function alvoNoRumo() {
  let m = null, md = 1e9; const alc = alcMira();
  for (const o of miraveis()) {
    const d = dist(o, eu); if (d > alc) continue;
    const n = E.usaPad ? Math.abs(difAng(eu.ang, angDe(o.x - eu.x, o.y - eu.y))) : noCursor(o);
    if (n < (E.usaPad ? 0.15 : 1e9) && n < md) { md = n; m = o; }
  }
  return m;
}
// v85: passa a mira para outro. Pela roda, em volta de você; pelo analógico, para o lado empurrado
function viraAlvo(passo, dx = 0, dy = 0) {
  const t = eu.trava, alc = alcMira(), l = miraveis().filter(o => o !== t && !o.fugiu && dist(o, eu) < alc && naVista(o)); if (!l.length) return;
  const volta = o => { const d = difAng(angDe(t.x - eu.x, t.y - eu.y), angDe(o.x - eu.x, o.y - eu.y)); return passo > 0 ? (d + 6.2832) % 6.2832 : (6.2832 - d) % 6.2832; };
  const nota = o => { if (passo) return volta(o) || 6.28; const x = o.x - t.x, y = (o.y - t.y) * 1.6, d = Math.hypot(x, y) || 1, reto = (x * dx + y * dy) / d; return reto < 0.25 ? 1e9 : d * (2 - reto); };
  const m = l.reduce((a, o) => (nota(o) < nota(a) ? o : a)); if (nota(m) >= 1e9) return;
  eu.trava = m; som.menu();
}
// quem estava na mira caiu: ela passa sozinha para o próximo que está brigando
function outroAlvo(o) {
  if (eu.trava !== o) return; eu.trava = null; if (eu.caido) return;
  const l = miraveis().filter(b => b !== o && b.ia === 'luta' && b.vida > 0 && dist(b, eu) < Math.min(700, alcMira()) && naVista(b)).sort((a, b) => dist(a, eu) - dist(b, eu));
  if (l.length) eu.trava = l[0];
}
// golpe pedido: começa já, ou fica guardado para emendar no fim do golpe ou do rolamento
function pedeGolpe(tipo) {
  largaGesto();
  if (eu.carrega || eu.levado) return;
  if (eu.estado === 'livre' && tipo === 'leve' && eu.correndo && armaDe(eu).classe !== 'arco' && Math.hypot(eu.vx, eu.vy) > 150) {   // golpe na corrida: avanço longo
    eu.agachado = false; comecaGolpe(eu, 'corrida', 0);
  }
  else if (eu.estado === 'livre') { eu.agachado = false; comecaGolpe(eu, tipo, 0); }
  else if (eu.estado === 'golpe' && eu.acao.t / eu.acao.dur > 0.35) eu.buffer = tipo === 'forte' ? 'forte' : 'golpe';
  else if (eu.estado === 'rola') eu.buffer = 'golpe';
}
function pedeRola(mx, my) {
  largaGesto();
  if (UTI.largaArmacao()) return;   // com a armação nas costas não se rola: ela vai para o chão
  if (eu.levado) return MEMB.solta(eu.levado.fera ? '' : 'Devagar.');
  if (eu.carrega) return;
  if (['livre', 'puxa', 'arma'].includes(eu.estado)) { eu.estado = 'livre'; eu.acao = null; comecaRola(eu, mx, my); }
  else if (eu.estado === 'dano') { if (sabe('esquiva', 3)) comecaRola(eu, mx, my); }
  else if (eu.estado === 'rola') { if (sabe('esquiva', 2) && !eu.acao.dupla && eu.acao.t / eu.acao.dur > 0.5 && comecaRola(eu, mx, my)) eu.acao.dupla = true; }
  else if (eu.estado === 'golpe') {   // cancela o fim do golpe (depois da parte que acerta)
    const k = eu.acao.t / eu.acao.dur;
    if (k > eu.acao.g.ativo[1]) { eu.estado = 'livre'; eu.acao = null; comecaRola(eu, mx, my); }
    else { eu.buffer = 'rola'; eu.rolaDir = [mx, my]; }
  }
}
function passoJogador(dt) {
  const n = eu.need, corpo = eu.corpo, A = G.semMao || BAS.encaixando() ? NADA : DES.preso() ? SO_USA : A_JOGO;   // v61: na jaula só dá para mexer na jaula
  passoLutador(eu, dt);
  if (eu.caido || G.evento) return;
  if (eu.trava && (eu.trava.caido || eu.trava.oculto || eu.trava.alto > 30 || dist(eu, eu.trava) > alcMira() * 1.2)) eu.trava = null;
  if (A.trocaArma()) trocaArma();
  if (A.trava()) { const tinha = eu.trava; eu.trava = tinha ? null : alvoMaisPerto(); if (!eu.trava) aviso(tinha ? 'Mira solta.' : 'Ninguém na mira.', 1); som.menu(); }
  let mx = A.movX(), my = A.movY();
  // mouse: clique num inimigo golpeia; clique em algo usável vai até lá; senão anda até o ponto
  if (E.mouse.clique && !G.semMao && !BAS.encaixando() && !UTI.olhando()) {
    const p = { x: E.mouse.clique.x + cam.x, y: E.mouse.clique.y + cam.y };
    const alvoB = miraveis().find(b => Math.hypot(b.x - p.x, (b.y - (b.fera ? 45 : 80) - p.y) * 0.8) < 80), longe = armaDe(eu).classe === 'arco';
    if (alvoB && dist(alvoB, eu) < (longe ? alcMira() : 260)) { eu.alvoMouse = null; if (!eu.trava && eu.estado === 'livre') { eu.ang = angDe(alvoB.x - eu.x, alvoB.y - eu.y); eu.dir = dirDe(eu.ang); } pedeGolpe('leve'); }
    else if (eu.trava) pedeGolpe('leve');
    else {
      const it = interativos().filter(c => Math.hypot(c.x - p.x, (c.y - p.y) * 1.4) < 80).sort((a, b) => Math.hypot(a.x - p.x, a.y - p.y) - Math.hypot(b.x - p.x, b.y - p.y))[0];
      eu.alvoMouse = p; eu.quer = it || null;
      if (['cata', 'enfaixa', 'bebe', 'come'].includes(eu.estado)) { eu.estado = 'livre'; eu.acao = null; }
    }
  }
  if (A.golpe()) pedeGolpe('leve');
  if (A.forte()) pedeGolpe('forte');
  if (A.rola()) pedeRola(mx, my);
  if (A.agacha() && !MEMB.arrasta(eu) && !eu.levado) { eu.agachado = !eu.agachado; aviso(eu.agachado ? 'Agachado: devagar, mas difícil de ver.' : 'De pé.', 1.6); }
  if (mx || my) { eu.alvoMouse = null; eu.quer = null; }
  else if (eu.alvoMouse && eu.estado === 'livre') {
    const dx = eu.alvoMouse.x - eu.x, dy = eu.alvoMouse.y - eu.y, d = Math.hypot(dx, dy);
    if (eu.quer && Math.hypot(eu.quer.x - eu.x, (eu.quer.y - eu.y) * 1.6) < eu.quer.alcance * 0.85) { const q = eu.quer; eu.alvoMouse = null; eu.quer = null; if (q.usa === 'revistar') BOL.aperta(q.ref, true); else usa(q); }
    else if (d < 4) eu.alvoMouse = null;
    else { mx = dx / d; my = dy / d; }
  }
  const forca = Math.min(1, Math.hypot(mx, my)), olhava = UTI.olhando();
  // catar e enfaixar levam um tempo, agachado; andar cancela
  if (['cata', 'enfaixa', 'minera', 'abre', 'furta', 'assa', 'bebe', 'come', 'faz'].includes(eu.estado) && forca > 0.1 && !(eu.estado === 'enfaixa' && sabe('cura', 1))) { eu.estado = 'livre'; eu.acao = null; }
  if (eu.estado === 'cata') {
    const a = eu.acao; a.t += dt;
    if (['cava', 'pica'].includes(a.gesto)) { if (CAV.bate(a)) { if (a.gesto === 'pica') { som.picareta('ferro'); barulho(a.c.x, a.c.y, 520); } else som.cata(); poeirinha(a.c.x, a.c.y - 8, 6); vibra(0.2, 45); } }
    else if (Math.floor(a.t * 6) !== Math.floor((a.t - dt) * 6)) { som.cata(); G.poeira.push({ x: a.c.x + entre(-30, 30), y: a.c.y - entre(10, 40), vx: entre(-40, 40), vy: entre(-60, -20), t: 0, v: 0.6, tam: 2, c: [120, 70, 40] }); }
    eu.ang = angDe(a.c.x - eu.x, a.c.y - eu.y); eu.dir = dirDe(eu.ang);
    if (a.t >= a.dur) { eu.estado = 'livre'; eu.acao = null; if (a.c.usa === 'achado') abreAchado(a.c.a); else catou(a.c); }
  } else if (eu.estado === 'assa') {
    const a = eu.acao; a.t += dt;
    eu.ang = angDe(a.c.x - eu.x, a.c.y - eu.y); eu.dir = dirDe(eu.ang);
    if (R() < dt * 6) G.poeira.push({ x: a.c.x + entre(-10, 10), y: a.c.y - 30, vx: entre(-8, 8), vy: entre(-40, -20), t: 0, v: 0.9, tam: 2, c: [120, 110, 100] });
    if (a.t >= a.dur) {
      eu.estado = 'livre'; eu.acao = null;
      const cru = Object.keys(COZIDO).find(id => conta(corpo.grade, id) > 0);
      if (cru && tira(corpo.grade, cru, 1)) {
        treina('cozinha', 0.2); const fica = COZIDO[cru]; if (guarda(corpo.grade, fica, 1)) largaChao(fica, 1); som.achou();
        aviso('A carne chia na brasa. Pronto: ' + ITENS[fica].nome.toLowerCase() + '.', 2.5);
        if (temCru()) { eu.estado = 'assa'; eu.acao = { c: a.c, t: 0, dur: 2.4 }; }   // tem mais: continua assando
      }
    }
  } else if (eu.estado === 'furta') {
    const a = eu.acao, c = a.c; a.t += dt;
    eu.ang = angDe(c.x - eu.x, c.y - eu.y); eu.dir = dirDe(eu.ang);
    if (a.t >= a.prox) {   // cada instante mexendo no caixote, um guarda pode olhar
      a.prox += 0.4; som.cata();
      if (c.dono === 'ferrugem') for (const gd of guardas) {
        const alcance = (eu.agachado ? 200 : 340) * (corpo.lampiaoAceso ? 1.8 : 1);
        if (Math.hypot(gd.x - eu.x, (gd.y - eu.y) * 1.3) < alcance && R() < (UTI.gazua() ? 0.18 : 0.35)) { pegoFurtando(c); return; }
      }
    }
    if (eu.estado === 'furta' && a.t >= a.dur) { eu.estado = 'livre'; eu.acao = null; if (UTI.gazua()) UTI.gastaGazua(); furtou(c); }
  } else if (eu.estado === 'abre') {
    const a = eu.acao; a.t += dt;
    eu.ang = angDe(a.c.x - eu.x, a.c.y - eu.y); eu.dir = dirDe(eu.ang);
    if (a.t >= a.prox && a.quieto) { a.prox += a.gesto === 'pica' ? 0.75 : 0.7; CAV.marca(a); if (a.gesto === 'pica') som.em(a.c.x).bloqueio(0.3); else if (a.gesto) som.cata(); else som.menu(); }
    else if (a.t >= a.prox) { a.prox += a.gesto === 'pica' ? 0.75 : 0.5; CAV.marca(a); som.picareta('ferro'); barulho(a.c.x, a.c.y, 520); faisca(a.c.x + entre(-6, 6), a.c.y - 70, '#ffe8a0', 3); }
    if (a.t >= a.dur) { eu.estado = 'livre'; eu.acao = null; if (a.fim) a.fim(); else soltaJoca(a.c); }
  } else if (eu.estado === 'minera') {
    const a = eu.acao, c = a.c, m = MINERIO[c.min];
    eu.ang = angDe(c.x - eu.x, c.y - eu.y); eu.dir = dirDe(eu.ang);
    a.t += dt;
    if (a.t >= a.prox) {   // a picareta bate: lascas, faísca, tremor, barulho que vai longe
      a.prox += 0.75 * (1 - tk('mineracao') * 0.008); a.batida++; CAV.marca(a); treina('mineracao', 0.05); treina('forca', 0.02);
      eu.fol -= 0.055; eu.folPausa = 0.6;
      const bx = c.x + entre(-20, 20), by = c.y - entre(30, 60), cor = c.min === 'cobre' ? [98, 180, 140] : c.min === 'sal' ? [236, 230, 216] : c.min === 'salRosa' ? [224, 150, 146] : [122, 58, 38];
      for (let i = 0; i < 8; i++) G.poeira.push({ x: bx, y: by, vx: entre(-110, 110), vy: entre(-170, -40), t: 0, v: entre(0.35, 0.7), tam: 1 + (R() * 3 | 0), c: i % 2 ? cor : [150, 134, 112], cai: true });
      if (c.min !== 'sal') faisca(bx, by, '#fff2c0', 4);
      som.picareta(c.min); G.tremor = Math.max(G.tremor, 0.08); vibra(0.25, 50); if (a.batida === 2) joca_diz('minera', 0.4);
      barulho(c.x, c.y, (c.min === 'sal' ? 380 : 620) * (sabe('mineracao', 2) ? 0.5 : 1));
      if (a.t >= m.tempo) {   // saiu um pedaço
        a.t = 0; a.prox = 0.55; a.bateu = 0;
        if (BAS.PROD.recebe(c.min, 1) > 0) { eu.estado = 'livre'; eu.acao = null; som.nao(); aviso('A mochila não tem lugar para mais minério.', 2.5); }
        else {
          c.carga--; som.achou(); NOR.cavou(c); COB.cavou(c); if (sabe('mineracao', 1) && R() < 0.25) BAS.PROD.recebe(c.min, 1); BAS.PROD.ajuda(c.min, c.x, c.y);
          if (c.carga <= 0 && c.atras !== G.dia && sabe('mineracao', 3) && R() < 0.4) { c.carga = 2; c.atras = G.dia; aviso('A laje cai e mostra outra por trás. Ainda tem.', 2.6); }
          G.brilhos.push({ x: c.x, y: c.y - 60, t: 0, v: 0.6 });
          if (c.carga <= 0) { eu.estado = 'livre'; eu.acao = null; aviso(c.min === 'sal' ? 'A laje acabou. O sal volta a crescer com os dias.' : 'O veio acabou. Leva dias para a pedra mostrar mais.', 3); }
        }
      }
      if (eu.estado === 'minera' && eu.fol < 0.08) { eu.estado = 'livre'; eu.acao = null; aviso('Sem fôlego para mais uma batida.', 2); }
    }
  } else if (eu.estado === 'bebe' || eu.estado === 'come') {
    const a = eu.acao; a.t += dt;
    if (a.t > 0.3 && !a.tocou) { a.tocou = true; som[a.toca](); }
    if (a.t >= a.dur) { eu.estado = 'livre'; eu.acao = null; a.fim(); if (PN.aberto) desenhaPainel(); }
  } else if (eu.estado === 'faz' || eu.estado === 'olha') UTI.passoGesto(dt, A, mx, my);
  else if (eu.estado === 'enfaixa') {
    const a = eu.acao; a.t += dt;
    if (a.t >= a.dur) { eu.estado = 'livre'; eu.acao = null; treina('cura', eu.sangra > 0.05 || eu.vida < 0.9 ? 0.35 : 0.1); HAB.gastaPano(); eu.sangra = 0; eu.vida = Math.min(1, eu.vida + 0.1 + tk('cura') * 0.005); som.enfaixa(); aviso('Você aperta o pano no corte. O sangue para.', 2.5); }
  }
  // andar: aceleração suave; travado num alvo, anda de lado olhando para ele
  eu.bloqueando = A.bloqueia() && eu.estado === 'livre' && !eu.agachado && !eu.levado && !MEMB.arrasta(eu) && (!armaDe(eu).semBloqueio || escudoNoBraco(corpo));
  if (eu.estado === 'livre' || eu.estado === 'puxa' || eu.estado === 'enfaixa' && sabe('cura', 1)) {
    if (eu.fol < 0.05) eu.cansado = true; else if (eu.fol > 0.35) eu.cansado = false;
    if (eu.cansado && G.t > (eu.proxOfego || 0)) { eu.proxOfego = G.t + 0.75; som.ofego(); }
    const noChao = MEMB.arrasta(eu), corre = !eu.carrega && !eu.levado && MEMB.corre(eu) && !UTI.naoCorre() && !CAT.naMao() && A.corre() && !eu.cansado && !eu.agachado && !eu.bloqueando && forca > 0.5 && eu.estado === 'livre' && eu.ferida.pernas < 0.75;
    if (A.corre() && eu.ferida.pernas >= 0.75 && !G.avisou.naoCorre) { G.avisou.naoCorre = 1; aviso('A perna não aguenta correr. Uma tala ajuda.', 2.5); }
    let vel = eu.estado === 'enfaixa' ? 52 : eu.estado === 'puxa' ? armaDe(eu).solto ? 92 : (sabe(armaDe(eu).tiro ? '' : 'arco', 1) ? 66 : 34) : eu.bloqueando ? 44 : noChao ? 98 : eu.agachado ? (sabe('furtivo', 1) ? 64 : 44) : corre ? 210 : eu.trava ? 82 : 98;
    if (n.sono > 0.85) vel *= 0.82;
    if (corre && FER.funda(eu, 'pernas')) vel *= 0.88;   // dá para correr mancando, mas não como antes
    if (eu.vida < 0.3) vel *= 0.82;
    if (eu.carrega) vel *= CAR.passada();
    if (eu.ferida.pernas > 0.4) vel *= 1 - 0.3 * SOLO.perna() * Math.min(1, (eu.ferida.pernas - 0.4) / 0.5);
    if (noVento()) vel *= 1 - 0.22 * G.torm;   // andar contra a areia
    if (raca().maquina) vel *= (G.pecasCasco && G.pecasCasco.perna ? 0.96 : 0.88) * (n.sede > 0.8 ? 0.8 : 1);   // pesado; fervendo, trava
    const kg = pesoTotal(corpo), max = cargaMax(corpo);
    if (kg > max) { if (!eu.carrega) vel *= passoDoPeso(kg, max); if (!G.avisou.peso) { G.avisou.peso = 1; aviso('Pesado demais: você anda devagar. Largue alguma coisa no menu.', 3.5); } } else G.avisou.peso = 0;
    vel *= (1 - lentidao(corpo)) * UTI.passada() * VAZ.passada(corre);
    vel *= 1 + tk('agil') * 0.006;
    { const lim = COM.limite(); if (lim < 1 && !eu.carrega) vel = Math.min(vel, (corre ? 210 : eu.agachado ? 64 : 98) * lim); }   // andar juntos: no passo de quem está mais lento
    vel = eu.levado ? MEMB.velLevado() : Math.min(vel * MEMB.passo(eu), corre ? MEMB.teto(eu) : 1e9);   // a perna que falta, a peça no lugar dela, ou as pernas de quem leva você
    vel = Math.min(vel, CAT.vel());   // puxando alguém: no passo de quem vem atrás
    const dd = Math.hypot(mx, my) || 1;
    const encara = (eu.trava || eu.estado === 'puxa') && !corre;
    anda(eu, mx / dd * vel * forca, my / dd * vel * forca * 0.78, dt, !encara);
    if (encara) {   // de frente para o alvo (ou para onde mira o arco: o alvo travado ou o mouse)
      let alvo = eu.ang;
      if (eu.trava) alvo = angDe(eu.trava.x - eu.x, eu.trava.y - eu.y);
      else if (alvoNoRumo()) { const o = alvoNoRumo(); alvo = E.usaPad && forca > 0.2 ? angDe(mx, my) : angDe(o.x - eu.x, o.y - eu.y); }
      else if (!E.usaPad) alvo = angDe(E.mouse.x + cam.x - eu.x, E.mouse.y + cam.y - eu.y);
      else if (forca > 0.2) alvo = angDe(mx, my);
      eu.ang += clamp(difAng(eu.ang, alvo), -16 * dt, 16 * dt); eu.dir = dirDe(eu.ang);
    }
    if (corre) { eu.fol = Math.max(0, eu.fol - (corpo.eq.pes && corpo.eq.pes.id === 'botas' ? 0.13 : 0.17) * (escudoNoBraco(corpo) ? 1.25 : 1) * (G.clima && G.clima.chao ? 1.35 : 1) * VAZ.cansa() * SOLO.cansa() * MEMB.folego(eu) * dt); eu.folPausa = 0.4; }
  }
  move(eu, dt);
  // carregando alguém: o corpo vai nas costas; perto dos guardas, entrega; em outro lugar, larga
  if (CAR.passo(dt, A, txt => {
    if (txt && $('dicaTexto').textContent !== txt) $('dicaTexto').textContent = txt;
    if (txt) botao('dicaBotao', 'usar'); $('dica').classList.toggle('on', !!txt && !G.semMao);
  })) return;
  if (G.monta && !G.monta.base) { if (!G.semMao) passoMonta(); return; }
  // usar o que está perto
  const perto = pertoDe();
  if (perto && !olhava && A.usar() && eu.estado === 'livre') { if (perto.usa === 'revistar') BOL.aperta(perto.ref); else usa(perto); }
  if (perto && eu.estado === 'livre' && !eu.bloqueando && !G.semMao) {
    const txt = textoDica(perto);
    if ($('dicaTexto').textContent !== txt) $('dicaTexto').textContent = txt;
    botao('dicaBotao', 'usar'); $('dica').classList.add('on');
  } else $('dica').classList.remove('on');

  // fome, sede e sono: sempre no tempo de verdade, mesmo com o dia claro mais comprido
  const C = G.clima = clima();
  passoClima(C, dt);
  const maq = raca().maquina;
  const calor = (hora() >= 10 && hora() < 16 && !eu.sub ? 1.35 : ehNoite() ? 0.7 : 1) * clamp(1 - solDe(corpo), 0.4, 1.2) * (G.queima > 0.5 ? 1.2 : 1) * (C.branco ? 1.25 : 1) * (C.sombraR < 1 ? 0.6 + 0.4 * C.sombraR : 1) * (ehNoite() || eu.sub ? 1 : MEMB.calor());
  if (maq) {   // v49, o Casco: óleo no lugar da fome, calor no lugar da sede, descanso no lugar do sono
    n.fome = Math.min(1, n.fome + dt / (30 * 60) * (eu.correndo ? 1.4 : 1));
    n.sede = clamp(n.sede + (C.ferve > 0.5 ? dt / (4.5 * 60) * HAB.sede() * C.ferve * VAZ.sede() * (eu.correndo ? 1.6 : 1) : -dt / (1.4 * 60) * (C.fogo ? 0.6 : 1)), 0, 1);
    n.sono = Math.min(1, n.sono + dt / (18 * 60) * raca().sono);
  } else {
    n.fome = Math.min(1, n.fome + dt / (28 * 60) * (1 + 0.3 * C.frio));
    n.sede = Math.min(1, n.sede + dt / (15 * 60) * HAB.sede() * calor * SOLO.sede() * VAZ.sede() * (eu.correndo ? 1.8 : 1) * raca().sede * (veste(corpo, 'cabeca') === 'panoAzul' && !eu.sub && !ehNoite() ? 0.85 : 1) * (noVento() && !BIO.tem('kohl') ? 1 + 0.7 * G.torm : 1) * (BIO.tem('doceSal') ? 0.6 : 1));
    n.sono = Math.min(1, n.sono + dt / (18 * 60) * raca().sono * (1 + 0.6 * C.frio) * VAZ.cansa() * (BIO.tem('velaVigilia') ? 0.4 : 1));
  }
  passoFontes(dt); passoCao(dt); passoCargas(dt);
  // v58: o corpo dá sinal (som e balão curto) e repete de tempo em tempo; por escrito, só na primeira vez
  const avisa = (k, lim, txt, dito, toca) => { if (n[k] > lim && G.t > (G.avisou[k] || 0)) { G.avisou[k] = G.t + (n[k] > 0.9 ? 25 : 55); IMS.sinal(k + (maq ? 'M' : ''), txt, eu, dito, toca); } else if (n[k] < lim - 0.15) G.avisou[k] = 0; };
  avisa('fome', 0.75, maq ? 'As juntas rangem secas. Falta óleo.' : 'A barriga ronca alto. Hora de comer alguma coisa.', maq ? 'Nhec... nhec' : 'Ronc...', maq ? 'range' : 'barriga');
  avisa('sede', maq ? 0.6 : 0.75, maq ? 'A chapa ferve no sol. Procure sombra, um teto ou água para jogar por cima.' : 'A boca seca. Melhor beber água.', maq ? 'Tssss...' : 'Cof... cof', maq ? 'chia' : 'tosse');
  avisa('sono', 0.8, maq ? 'O corpo pede parada. Hora de desligar um pouco.' : 'Os olhos pesam. Hora de dormir.', maq ? '...' : 'Uaaah...', maq ? 'range' : 'boceja');
  if (n.sede > 0.92 && !G.avisou.sedeFim) { G.avisou.sedeFim = 1; som.alerta(); aviso(maq ? 'A chapa vai travar. Água por cima, sombra ou teto, agora.' : 'A vista escurece. Sem água, você cai.', 4.5); } else if (n.sede < 0.8) G.avisou.sedeFim = 0;
  if (n.fome >= 1) eu.vida -= 0.003 * dt;
  else if (!maq && n.fome < 0.7 && n.sede < 0.7 && eu.sangra < 0.03 && eu.estado === 'livre' && G.queima < 0.5 && C.frio < 0.6) eu.vida = Math.min(1, eu.vida + 0.006 * dt);   // o Casco não sara sozinho
  if (eu.vida <= 0 && !eu.caido) derruba(eu, null);
  if (eu.caido || G.evento) return;
  if (n.sede >= 1) { som.desmaio(); aviso(maq ? 'A chapa ferve e as juntas travam. Tudo apaga.' : (escuridao() > 0.2 ? 'A sede vence. Tudo escurece.' : 'O sol vence. Tudo escurece.'), 2.5); 
    const b = [...bandidos.filter(b => !b.caido && !b.oculto && !b.dorme && !b.apagado && !amistoso(b) && !protegido(b)), ...ferasBravas().filter(f => f.ia === 'luta')].filter(b => !!b.sub === !!eu.sub && dist(b, eu) < 450).sort((x, y) => dist(x, eu) - dist(y, eu))[0];
    if (b) { n.sede = maq ? 0.3 : 0.6; eu.ultimo = null; derruba(eu, b); return; }   // apagou na frente do inimigo: quem acha você é ele
    comecaEvento('desmaio'); return; }
  if (n.sono >= 1) { aviso('Você cai no sono ali mesmo, na areia.', 2.5); comecaEvento('sono', { seguro: false, caiu: true }); }
}

// ---------- clima: o sol de dia, o frio de noite e a areia quente; a roupa protege ----------
// sol: o quanto o sol pega na pele agora (0 a 1). frio: o quanto o frio da noite pega (0 a 1). chao: areia quente nos pés
const pertoDoFogo = () => M.fogos.some(f => f && f.fogo !== false && Math.hypot(f.x - eu.x, f.y - eu.y) < (f.r || 260));
function clima() {
  const h = hora(), dentro = !!eu.sub, fogo = pertoDoFogo();
  const forte = !dentro && h >= 9 && h < 17 ? clamp(Math.min(h - 9, 17 - h) / 2, 0, 1) : 0;   // o sol sobe até as 11h e cai depois das 15h
  const branco = noBrancoVivo(eu), fenda = !dentro && naFenda(eu.x, eu.y);   // v53: no sal o sol bate duas vezes; na fenda, quase não bate
  const reg = dentro ? null : regiaoEm(eu.x, eu.y, 0.95), id = reg && reg.id, sombraR = id === 'canions' ? (h > 11 && h < 13.5 ? 0.7 : 0.35) : id === 'verde' ? 0.45 : id === 'cinzas' ? 0.7 : (id === 'dunas' ? 1.15 * DUN.sombra() : 1) * (UTI.sombra() ? 0.4 : 1) * (VID.cargaPerto('sombra', 130) ? 0.4 : 1) * (VAZ.fresco() ? 0.35 : 1);   // v56: o paredão, a copa e a fumaça tapam o sol
  const sol = forte * sombraR * (fenda ? 0.3 : 1) * clamp((branco ? 1.3 : 1) - solDe(eu.corpo) * 1.4, 0, 1) * (BIO.tem('barroBranco') ? 0.35 : 1);
  const noite = h >= 20 || h < 5.5 ? 1 : h >= 18.5 ? (h - 18.5) / 1.5 : h < 7 ? (7 - h) / 1.5 : 0;
  const frio = dentro || fogo ? 0 : clamp(noite * (1 - frioDe(eu.corpo) / 0.55) * (2 - raca().folNoite) * (branco ? 1.4 : fenda ? 0.6 : 1) * HAB.frio() * (BIO.tem('paoBrasa') ? 0.4 : 1) * (VID.cargaPerto('la', 150) ? 0.1 : 1), 0, 1);
  const chao = !dentro && (!eu.corpo.eq.pes || eu.corpo.eq.pes.id === 'botasFeltro') && h >= 11 && h < 15.5;
  // v49: o Casco não tem pele nem sente frio; a chapa esquenta no sol forte (um manto ou chapéu fazem sombra nela)
  if (raca().maquina) return { sol: 0, frio: 0, chao: false, dentro, fogo, branco, reg: id, sombraR, ferve: forte * sombraR * (fenda ? 0.3 : 1) * clamp((branco ? 1.25 : 1) - solDe(eu.corpo) * 0.9, 0.3, 1) };
  return { sol, frio, chao: chao && !fenda && id !== 'verde' && id !== 'canions', dentro, fogo, branco, reg: id, sombraR };
}
function passoClima(C, dt) {
  // queimadura de sol: sobe com a pele exposta no meio do dia, sara na sombra e de noite
  G.queima = raca().maquina ? 0 : clamp((G.queima || 0) + (C.sol > 0.45 ? dt / (5 * 60) * C.sol * (C.branco ? 1.5 : 1) : -dt / (8 * 60)), 0, 1);   // chapa não queima
  const avisa = (k, sim, txt, dito, toca) => { if (sim && G.t > (G.avisou[k] || 0)) { G.avisou[k] = G.t + 60; IMS.sinal(k, txt, eu, dito, toca, 4); } };   // v58: sinal, não caixa de texto
  avisa('queima', G.queima > 0.3, 'O sol queima a pele. Uma camisa ou um chapéu ajudam, e a sombra também.', 'Ai...', 'chia');
  avisa('frio', C.frio > 0.45, 'O frio da noite morde. Roupa grossa, uma fogueira ou um teto ajudam.', 'Brrr...', 'treme');
  avisa('chao', C.chao && eu.correndo, 'A areia queima os pés descalços. Correr cansa mais.', 'Ai, ai, ai!', null);
  // v53: o clarão do sal. Óculos quase resolvem, aba de chapéu ajuda, e os Escamados nasceram para isso
  const cab = eu.corpo.eq.cabeca && eu.corpo.eq.cabeca.id, h = hora();
  const alvo = C.branco && h > 8 && h < 17.5 ? clamp(Math.min(h - 8, 17.5 - h) / 2, 0, 1) * (1 - ({ oculos: 0.9, chapeu: 0.55 }[cab] || (cab ? 0.35 : 0))) * (eu.raca === 'escamado' ? 0.35 : 1) * (1 - (G.torm || 0)) * (BIO.tem('kohl') ? 0.15 : 1) : 0;
  G.ofusca = (G.ofusca || 0) + (alvo - (G.ofusca || 0)) * Math.min(1, dt * (alvo > (G.ofusca || 0) ? 0.35 : 1.2));
  avisa('ofusca', G.ofusca > 0.5, 'O chão devolve o sol nos olhos. Óculos ou uma aba de chapéu ajudam.', 'Argh, essa luz...', null);
  eu.treme = C.frio > 0.6 && !eu.caido;
}

// ---------- passo do jogo (1/60 s) ----------
// O jogo só para no menu de pausa (e nas telas de salvar, carregar e opções). Na mochila, na loja, nas conversas
// e nos menus de escolha o mundo segue andando: o sol, os bichos, os bandidos e quem está lutando com você.
const NADA = new Proxy({}, { get: () => () => 0 });   // as mãos do jogador ocupadas no menu: nenhum botão vale no mundo
const A_JOGO = A;
const SO_USA = new Proxy({}, { get: (_, k) => (k === 'usar' ? () => A_JOGO.usar() : () => 0) });   // na jaula, só o botão de usar
// quem está conversando ou negociando com você fica parado até o fim, também com as opções ou a loja abertas
G.falando = p => !p.oculto && !p.caido && (!!G.fala && G.fala.quem === p.nome || !!G.prosa && G.prosa.c === p);
function passoProsa(dt) {
  const p = G.prosa; if (!p) return;
  if (G.fala || G.menu || PN.aberto) p.t = 2.5; else p.t -= dt;   // terminou: ainda espera um instante, e segue
  if (p.t <= 0 || dist(p.c, eu) > 420) G.prosa = null;
}
const pausado = () => !!(G.menu && G.menu.pausa) || BAS.guiaParado() || SAB.aberto();
function passo(dt) {
  contaPasso(); NO_PASSO.n++; G.t += dt; passoProsa(dt); IMS.passoCorpo(dt, pausado());
  E.emMenu = !!(CRI.aberto() || G.menu || G.fala || G.modo !== 'jogo' || PN.aberto || BAS.aberto() || SAB.aberto() || BAS.encaixando());
  lePad(dt);
  if (E.apertou.has('F3')) { OPC.fps = !OPC.fps; guardaOpc(); $('fps').classList.toggle('on', OPC.fps); }
  let livre = false;   // a entrada vai para o mundo (nenhum menu aberto)
  if (G.menu) menuPasso(dt);
  else if (CRI.aberto()) { CRI.passo(dt); return; }
  else if (PN.aberto) painelPasso(dt);
  else if (G.modo === 'abertura') { aberturaPasso(dt); return; }
  else if (G.modo !== 'jogo') return;
  else if (G.fala) falaPasso(dt);
  else if (SAB.aberto()) SAB.passoTela(dt);
  else if (BAS.aberto()) BAS.passoLista(dt);
  else livre = true;
  if (G.modo !== 'jogo' || pausado()) return;
  G.semMao = !livre;
  if (G.evento) { eventoPasso(dt); efeitos(dt); return; }
  if (livre) {
    if (A.pausa()) { if (BAS.encaixando()) BAS.larga(true); else if (G.monta) { G.monta = null; aviso('Deixou a fogueira para depois.', 1.5); } else abrePausa(); return; }
    if (E.apertou.has('Tab') || E.apertou.has('KeyI')) { abrePainel(ctxPainel, 'personagem'); return; }
    if (E.apertou.has('KeyO')) { abreOrdens(); return; }
    if (E.apertou.has('KeyB') && !G.monta) { if (BAS.pode()) BAS.abre(); else FOG.construir(); return; }
    if (E.pad.aperta.has(8)) { G.selT = 0; G.selMundo = true; }
    if (G.selMundo && E.pad.segura.has(8) && (G.selT += dt) >= 0.4) { G.selMundo = false; abreOrdens(); return; }
    if (G.selMundo && E.pad.solta.has(8)) { G.selMundo = false; abrePainel(ctxPainel, 'personagem'); return; }
    if (A.mapa()) { abrePainel(ctxPainel, 'mapa'); return; }
    if (eu.trava && (E.mouse.roda || E.pad.vira)) { if (E.mouse.roda) viraAlvo(Math.sign(E.mouse.roda)); else viraAlvo(0, ...E.pad.vira); E.mouse.roda = 0; }   // v85: com a mira travada, a roda (ou o analógico direito) passa para outro
    if (eu.estado === 'puxa' && !G.semMao && armaDe(eu).classe === 'arco' && !armaDe(eu).tiro && (A.usar() || A.agacha())) { UTI.trocaFlecha(); for (const k of ['KeyE', 'KeyC', 'ControlLeft', 'ControlRight']) E.apertou.delete(k); E.pad.aperta.delete(3); E.pad.aperta.delete(4); }   // com a corda na mão, troca a flecha
    if (A.zoomPerto()) mudaZoom(1);
    if (A.zoomLonge() && !mudaZoom(-1) && E.pad.aperta.has(7)) { abrePainel(ctxPainel, 'mapa'); return; }
  }
  if (G.parada > 0) { G.parada -= dt; efeitos(dt); return; }   // parada curta no impacto do golpe
  G.min += dt * ritmo(G.min);
  if (G.min >= 1440) { G.min -= 1440; G.dia++; }
  if (G.min >= 360 && G.amanheceu < G.dia) amanhecer();
  efeitosTreino();
  passoJogador(dt);
  passoTreino(dt); HAB.passo(dt);
  for (const b of bandidos) passoBandido(b, dt);
  COM.pisou();
  COM.fuga(dt, [...bandidos.filter(b => b.ia === 'luta' && !b.arena && !b.caido && !b.oculto), ...ferasBravas().filter(b => b.ia === 'luta')]);
  for (const j of NOSSOS) passoAmigo(j, dt);
  { const m = merc(); if (m) passoAmigo(m, dt); }
  if (eu.sangra > 0.25 && R() < dt * 0.3) joca_diz('ferido', 0.7);
  if (G.min > 19.5 * 60 && G.min < 19.6 * 60) joca_diz('noite', 0.05);
  passoCalangos(dt);
  for (const f of FERAS) if (f.sumiu) SOLO.fera(f, dt); else passoFera(f, dt);
  segueNoTunel();
  COM.treinado(); eu.corpo.ajuda = COM.ajuda();
  passoFlechas(dt);
  IMS.passo(dt);
  passoMoradores(dt);
  for (const gd of todosGuardas()) passoGuarda(gd, dt);
  passoPassantes(dt); passoViajantes(dt); passoFendas(dt); POVO.passo(dt); VPE.passo(dt); COB.passo(dt); VID.passo(dt); EST.passo(dt); DON.passo(dt); EMB.passo(dt); CAN.passo(dt); CIN.passo(dt); ARC.passo(dt); VER.passo(dt); BAS.passo(dt); DUN.passo(dt); NOR.passo(dt); DIN.passo(dt); DES.passo(dt); DON.fumaca(dt);
  MEMB.passa(dt); PES.passo(dt); BOL.passo(dt); ESC.passo(dt); UTI.passo(dt); CAV.passo(); PRO.passo(dt); SEG.passo(dt); RIV.passo(dt); CAT.passo(dt); VAZ.passo(dt); BIO.passo(); COMC.passo(dt); FAC.passo(dt); SOLO.passo(dt);
  passoFogueiras(); CEN.passo(dt); SAB.passo(dt); if ((autoT += dt) > 300) salvaSozinho(); if (!disseCtrl && (E.apertou.has('ControlLeft') || E.apertou.has('ControlRight'))) { disseCtrl = true; aviso('Agachar agora é no ' + tecla('C', 'LB') + ': Ctrl com W fecha a aba do navegador.', 5); }
  if (!(eu.sub && casaEm(eu.x, eu.y)) && !(G.torm > 0.6 && !eu.sub)) (eu.sub ? descobreSub(G.vistoSub, eu.x, eu.y) : DUN.semMapa() || VAZ.semMapa() || descobre(G.visto, eu.x, eu.y));
  if ((G.loreT = (G.loreT || 0) - dt) < 0) { G.loreT = 1; vePaginas(); }
  efeitos(dt);
}
function efeitos(dt) {
  for (const p of G.poeira) {
    p.t += dt; p.x += p.vx * dt; p.y += p.vy * dt; p.vy += (p.cai ? 260 : 30) * dt;
    if (p.chao && p.y >= p.chao && p.vy > 0) { G.sangue.push({ x: p.x, y: p.chao, t: 0, tam: p.tam, oleo: p.oleo }); p.t = p.v; }
  }
  if (G.sangue.length > 360) G.sangue.splice(0, G.sangue.length - 360);
  G.poeira = G.poeira.filter(p => p.t < p.v);
  for (const f of G.faiscas) { f.t += dt; f.x += f.vx * dt; f.y += f.vy * dt; }
  G.faiscas = G.faiscas.filter(f => f.t < f.v);
  for (const b of G.brilhos) b.t += dt;
  G.brilhos = G.brilhos.filter(b => b.t < b.v);
  for (const s of G.sangue) s.t += dt;
  for (const p of G.pegadas) p.t += dt;
  for (const z of G.zzz) z.t += dt;
  for (const a of G.aneis) a.t += dt;
  for (const n of G.nums) n.t += dt; if (G.nums.length) G.nums = G.nums.filter(n => n.t < n.v);
  G.aneis = G.aneis.filter(a => a.t < a.v);
  G.zzz = G.zzz.filter(z => z.t < 2.4);
  while (G.pegadas.length && G.pegadas[0].t > 70) G.pegadas.shift();
  if (G.sangue.length && G.sangue[0].t > 40) G.sangue.shift();
  const claro = escuridao() < 0.5;
  for (const m of M.MONTES) if (m.vazioDia < 0 && claro) { m.brilho -= dt; if (m.brilho < 0) { m.brilho = entre(1.5, 4); G.brilhos.push({ x: m.x + entre(-30, 30), y: m.y - entre(20, 50), t: 0, v: 0.5 }); } }
  for (const a of G.areiaVento) { a.x += a.v * dt; a.y += a.v * 0.12 * dt; if (a.x > 2000) { a.x -= 2000; a.y = R() * 1200; } if (a.y > 1200) a.y -= 1200; }
  G.tremor = Math.max(0, (G.tremor || 0) - dt);
  passoTormenta(dt); passoSemVoce(dt); passoNoite(dt); passoMiragem(dt); passoAves(dt);
  const mola = Math.pow(0.0004, dt); G.kick.x *= mola; G.kick.y *= mola;
  const df = Math.min(...M.fogos.filter(f => f.fogo !== false).map(f => Math.hypot(eu.x - f.x, eu.y - f.y)));
  ambiente(G.t, 0.03 + 0.02 * (1 - escuridao()) + (eu.sub ? 0.04 : abrigado() ? 0.16 : 0.3) * (G.torm || 0), clamp(1 - df / 500, 0, 1) * 0.05, escuridao(), clamp(1 - Math.hypot(eu.x - LUGAR.ferrugem.x, eu.y - LUGAR.ferrugem.y) / 900, 0, 1), ...IMS.ouve(dt));
  const brigando = bandidos.filter(b => !b.caido && b.ia === 'luta' && Math.hypot(b.x - eu.x, b.y - eu.y) < 900);
  const bichos = ferasBravas().filter(f => f.ia === 'luta' && f !== CAO && dist(f, eu) < 900 && !f.carga);   // v58: bicho que ataca também muda a música
  musica(brigando.some(b => b.chefe) || bichos.some(f => FERA[f.fera].grande) ? 'chefe' : brigando.length || bichos.length ? 'luta' : ARC.noArca() ? 'menu' : escuridao() > 0.55 && !eu.sub ? 'noite' : noBranco(ondeNoMapa().x, ondeNoMapa().y) ? 'sal' : escuridao() > 0.55 ? 'noite' : 'dia', OPC.musica);
  // câmera: segue com folga para onde você anda; com mira travada, fica entre você e o alvo
  let cx = eu.x + eu.vx * 0.35, cy = eu.y - 40 + eu.vy * 0.35;
  const foco = BAS.foco() || NOR.foco() || UTI.foco(); if (foco) { cx = foco.x; cy = foco.y; }   // v63: escolhendo onde pôr uma peça
  if (eu.trava) { cx = eu.x * 0.65 + eu.trava.x * 0.35; cy = (eu.y - 40) * 0.65 + (eu.trava.y - 40) * 0.35; }
  // na loja, a câmera sobe até a prateleira caber, sem você sair por baixo
  if (TELA.dentro !== !!eu.sub) { TELA.dentro = !!eu.sub; if (TELA.zoom < 1) { ajusta(); cam.x = cx - VW / 2; cam.y = cy - VH / 2; } }
  if (eu.sub && !foco) { const C = casaEm(eu.x, eu.y); if (C && LOJA_POR_DENTRO.includes(C.id)) cy = Math.min(cy, Math.max(C.sala[1] - 212 + VH / 2, eu.y + 54 - VH / 2)); }
  cx -= VW / 2; cy -= VH / 2;
  cam.x += (cx - cam.x) * Math.min(1, dt * 5); cam.y += (cy - cam.y) * Math.min(1, dt * 5);
  if (!eu.sub) { const v = UTI.foco() || eu; M.terras.perto(v.x, v.y, M.coisas); }   // pela luneta, monta o que está lá longe
  if (eu.sub) { const B = noFundo(eu.x, eu.y) ? FUNDO.box : nasVilas(eu.x, eu.y) ? VILAS.box : TUNEL.box; cam.x = clamp(cam.x, B[0], B[2] - VW); cam.y = clamp(cam.y, B[1], B[3] - VH); }
  else { cam.x = clamp(cam.x, 0, Math.max(0, MW - VW)); cam.y = clamp(cam.y, 0, Math.max(0, MH - VH)); }
}

// ---------- desenho ----------
// ---------- sombra comprida que acompanha o sol: a silhueta de cada coisa, esticada no chão para longe do sol ----------
const SIL = new Map(), SEM_NOME = new WeakMap(); let nSem = 0;
const nomeDaImg = img => { if (img.src) return img.src; let n = SEM_NOME.get(img); if (!n) SEM_NOME.set(img, n = 'sem' + ++nSem); return n; };   // desenho montado na hora não tem arquivo: sem um nome só dele, um usava a sombra do outro
function silhueta(img, sx = 0, sy = 0, w = img.width, h = img.height) {   // pedaço da imagem pintado de uma cor só (guardado)
  if (img === VAZIO) return img;
  if (img.sombra) return img;   // a peça nítida já traz a silhueta pronta
  const k = nomeDaImg(img) + '|' + sx + '|' + sy + '|' + w + '|' + h;
  let c = SIL.get(k);
  if (!c) {
    if (SIL.size > 600) for (const [v] of SIL) { SIL.delete(v); if (SIL.size <= 590) break; }   // a memória não cresce sem fim: saem as que estão paradas há mais tempo
    c = document.createElement('canvas'); c.width = w; c.height = h;
    const cx = c.getContext('2d', { willReadFrequently: true }); cx.drawImage(img, sx, sy, w, h, 0, 0, w, h);   // fora da placa: senão a folha inteira iria para lá
    cx.globalCompositeOperation = 'source-in'; cx.fillStyle = 'rgb(84, 46, 26)'; cx.fillRect(0, 0, w, h);
  } else SIL.delete(k);
  SIL.set(k, c);   // a usada agora vai para o fim da fila
  return c;
}
function solAgora() {
  const h = hora();
  if (h < 6.15 || h > 17.85) return null;
  const ph = Math.PI * (h - 6) / 12, e = Math.sin(ph), L = clamp(0.42 / Math.max(e, 0.12), 0.35, 2.6);
  return { sx: -Math.cos(ph) * L, sy: -0.3 * L, a: 0.34 * clamp((e - 0.04) * 5, 0, 1) };
}
function sombraLonga(S, img, sx, sy, w, h, x, y, ox, oy, f = 1, d = 1, vira = false) {   // f encurta: casa vista de cima tem telhado, não só altura
  g.save(); g.globalAlpha = S.a; g.translate(Math.round(x), Math.round(y)); g.transform(1, 0, -S.sx * f, -S.sy * f, 0, 0);
  if (vira) g.scale(-1, 1);
  g.drawImage(silhueta(img, sx, sy, w, h), -ox, -oy, w / d, h / d); g.restore();
}
// a largura do pé de uma peça (só o que encosta no chão), para a sombra de contato não passar do tamanho dela
const PE_PECA = new WeakMap();
function peDaPeca(c) {
  let r = PE_PECA.get(c.img);
  if (r) return r;
  r = { w: c.img.width * 0.5, dx: 0 };
  try {
    const W = c.img.width, y0 = Math.max(0, Math.round(c.oy) - 14), hh = Math.min(c.img.height - y0, 18);
    const cv = document.createElement('canvas'); cv.width = W; cv.height = hh;
    const cx = cv.getContext('2d', { willReadFrequently: true }); cx.drawImage(c.img, 0, -y0);
    const d = cx.getImageData(0, 0, W, hh).data;
    let a = W, b = -1;
    for (let y = 0; y < hh; y++) for (let x = 0; x < W; x++) if (d[(y * W + x) * 4 + 3] > 120) { if (x < a) a = x; if (x > b) b = x; }
    if (b >= a) r = { w: b - a + 1, dx: (a + b) / 2 - c.ox };
  } catch (e) { /* imagem sem acesso aos pixels: fica a estimativa */ }
  PE_PECA.set(c.img, r);
  return r;
}
function sombra(x, y, rx, ry, a = 0.26) {
  g.fillStyle = `rgba(96, 52, 30, ${a * (1 - escuridao() * 0.7)})`;
  g.beginPath(); g.ellipse(x + rx * 0.12, y, rx, ry, 0, 0, 6.283); g.fill();
}
// as grades da frente da jaula, por cima do preso
function gradesDaJaula(j = M.jaula) {   // posições medidas na imagem da jaula
  const x0 = Math.round(j.x), y0 = Math.round(j.y);
  for (const dx of [-42, -29, -16, -3, 10, 24, 37]) {
    g.fillStyle = '#4a4e4c'; g.fillRect(x0 + dx, y0 - 93, 3, 105);
    g.fillStyle = '#9aa09c'; g.fillRect(x0 + dx + 1, y0 - 93, 1, 105);
  }
}
// o que vai na cabeça e a arma guardada nas costas: um desenho por direção, que acompanha a cabeça e o tronco
// o protagonista em camadas (heroi.js): o que está vestido vira a lista de folhas e as trocas de cor
function vesteEu() { const c = eu.cara && !eu.cara.antiga ? eu.cara : null; return HEROI.veste({ raca: corpoEu(), ...(c ? { esc: AP.escala(c) } : {}), ...vestido(eu.corpo, DES.camadas(), DES.recente() && !raca().maquina && (eu.raca === 'escamado' ? '#c07a5a' : '#b04438'), FAC.emblema(), c), membros: MEMB.desenho(eu) }); }   // marca nova ainda está vermelha
const vesteJoca = joca => HEROI.veste({ raca: joca.camada, ...vestido(joca.corpo), membros: MEMB.desenho(joca) }, joca.nosso);   // o corpo é dele; a roupa é a de todo mundo
// gente do mundo desenhada com as mesmas peças (o barbeiro): só fica na memória perto de você
const vesteNpc = p => HEROI.veste({ raca: AP.corpoDe(p.cara), esc: AP.escala(p.cara), ...vestido(p.corpo, [], '', null, p.cara), membros: MEMB.desenho(p) }, p.nosDe || (p.nosDe = 'npc_' + p.nome));
function vestido(corpo, marcas = [], cicatriz = '', emblema = null, cara = null) {
  const corDe = s => corpo.eq[s].cor || ITENS[corpo.eq[s].id].cor;   // v66: peça tingida pela Dona Íris
  const id = s => corpo.eq[s] && corpo.eq[s].id, it = s => corpo.eq[s] && ITENS[corpo.eq[s].id], calca = it('pernas') && id('pernas') !== 'tanga';
  const cores = {}, pe = it('pes');
  if (it('tronco')) { cores.camisa = [corDe('tronco'), 1]; cores.camisa_clara = [corDe('tronco'), 1.2]; cores.camisa_escura = [corDe('tronco'), 0.74]; }
  if (calca) { const c = corDe('pernas'); cores.calca = [c, 1]; cores.calca_clara = [c, 1.25]; cores.calca_escura = [c, 0.76]; }
  if (pe) { cores.bota = [corDe('pes'), 1]; cores.bota_clara = [corDe('pes'), 1.28]; cores.bota_escura = [corDe('pes'), 0.72]; }
  if (cicatriz) cores.cicatriz = [cicatriz, 1];
  if (emblema) ['', '_clara', '_escura'].forEach((s, i) => { cores['emblema' + s] = [emblema.cor[i], 1]; });   // o pano da facção (faccoes.js)
  const roupaDe = [calca ? 'calca' : 'trapo',
    pe && (['botasFeltro', 'sandaliaDuna', 'botasVento'].includes(id('pes')) ? id('pes') : pe.sola ? 'sandalia' : id('pes') === 'botasCano' ? 'botasAltas' : 'botas'), it('pernas') && it('pernas').forma, it('tronco') && (it('tronco').forma || 'camisa')];
  const pano = ['mascara', 'panoAzul'].includes(id('cabeca')) && id('cabeca'), semTopo = it('cabeca') && EXTRA_CABECA.includes(id('cabeca')), mochila = corpo.eq.mochila && MOCHILA_DE(corpo), peito = emblema && emblema.camada;
  if (cara) { const f = AP.folhas(cara); return { cores: { ...f.cores, ...cores }, camadas: ['base', ...f.baixo, ...marcas, ...roupaDe, ...f.cima, ...(semTopo ? [] : f.topo), pano, peito, mochila].filter(Boolean) }; }
  return { cores, camadas: ['base', ...marcas, !semTopo && 'topo', pano, ...roupaDe, peito, mochila].filter(Boolean) };
}
const emCamadas = corpo => corpo === eu.corpo || corpo.camadas || NOSSOS.some(j => j.corpo === corpo);   // quem se veste peça por peça
const MOCHILA_DE = corpo => (['armacao', 'odre'].includes(corpo.eq.mochila.id) ? corpo.eq.mochila.id : 'mochila');
const EXTRA_CABECA = ['panoAzul', 'chapeu', 'lenco', 'capacete', 'capaceteF', 'turbante', 'capuz', 'veuB', 'elmoD', 'chapeuSal'];   // o que vai na cabeça e esconde o cabelo, a crista ou a antena
// a folha de quem tem desenho próprio: o seu (em camadas) ou o de um morador. { A, k } para ARTE.desenha, ou null
function desenhoDe(p, q, linha) {
  if (p.carregado) return CAR.desenho(p);
  if (p === eu || p?.nosso) { const u = p === eu ? vesteEu() : vesteJoca(p), A = u && (p !== eu && HEROI.espera(p, u, q, linha) || HEROI.quadro(u, q, linha, mapaDeCores)); if (A) p.ultA = A; return A ? { A, k: A.k, anc: HEROI.ancora(u, A.q, linha) } : null; }
  if (p.cara) { const u = vesteNpc(p), A = u && (HEROI.espera(p, u, q, linha) || HEROI.quadro(u, q, linha, mapaDeCores)); if (A) p.ultA = A; return A ? { A, k: A.k, anc: HEROI.ancora(u, A.q, linha) } : null; }
  if (q === 'parado' && naCadeira(p)) {   // v58: os fregueses do bar, sentados
    const A = ARTE.pede('sentado/' + p.arte, performance.now() / 1000), k = A && ARTE.quadro(A, 'sentado', p.sentado);
    if (k && linha === p.dir) return { A, k, anc: ARTE.ancora(A, 'sentado', p.sentado), sentado: true };
  }
  const pr = CAT.folha(p); if (pr) {   // de mãos presas: folha própria; enquanto ela não chega, o andar de sempre
    const A = ARTE.pede(pr, performance.now() / 1000), k = A && ARTE.quadro(A, q, linha); if (k) return { A, k, anc: ARTE.ancora(A, q, linha) };
    q = p.engaiolado ? 'agachado' : p.anda ? 'passo' + (1 + Math.floor(p.ph) % 8) : 'parado'; }
  const A = arteDe(p), k = A && ARTE.quadro(A, q, linha); return k ? { A, k, anc: ARTE.ancora(A, q, linha) } : null;
}
const folhaDasCostas = nome => ['costas_arcoLongo', 'costas_besta'].includes(nome) ? 'extras3' : /^costas_arco./.test(nome) ? 'extras4' : 'extras2';
const JUNTO = id => ({ zarabatana: 9, besta: 9, arcoLongo: 22, arcoMastro: 21 })[id] || 16;   // o tanto que a mochila ocuparia
// o brilho da têmpera na arma guardada nas costas (tempera.js)
function brilhaPeca(cx, folha, q, linha, ef, x, y) {
  const N = ef && NITIDA[folha], r = N && N.q[linha + ',' + N.col[q]];
  if (r) TEM.brilha(cx, { img: N.img, r, dx: (r[4] - N.ox) / N.d, dy: (r[5] - N.oy) / N.d, w: r[2] / N.d, h: r[3] / N.d }, folha + q + linha, ef, x, y);
}
function desenhaExtras(cx, corpo, q, linha, x, y, naMao, A = null, anc2 = null, soCabeca = false) {
  if (q === 'caido' || q.startsWith('rola')) return;
  const anc = EXTRA.info.ancoras[EXTRA.info.linhas[linha]], ref = anc.parado, cur = anc2 || anc[q] || ref;
  const poe = (nome, a, mx = 0, my = 0) => {
    const novo = nome.startsWith('costas_') && ARMA_NOVA.has(nome.slice(7)), F2 = folhaDasCostas(nome), N2 = novo && folhaNova(F2);
    if (novo ? !N2 || N2.col[nome] === undefined : EXTRA.col[(OUTRA_COR[nome] || [nome])[0]] === undefined) return;
    const d = NITIDA.extras ? 2 : 1, dx = Math.round((cur[a][0] - ref[a][0]) * d) / d, dy = Math.round((cur[a][1] - ref[a][1]) * d) / d;
    poePeca(cx, novo ? F2 : 'extras', nome, linha, x + dx + mx, y + dy + my);
    if (costas && costas.ef && nome === 'costas_' + costas.id) brilhaPeca(cx, novo ? F2 : 'extras', nome, linha, costas.ef, x + dx + mx, y + dy + my);
  };
  const costas = naMao || escudoNoBraco(corpo) && !corpo.eq.arma1 ? corpo.eq.arma2 : corpo.eq.arma1;
  if (costas && !soCabeca && !/^(carrega|rasteja|levado)/.test(q) && !(costas.id === 'escudo' && escudoNoBraco(corpo))) {   // as armas foram desenhadas por cima da mochila: sem ela, encostam no corpo
    const semM = !(corpo.eq.mochila && (!A || emCamadas(corpo))), nome = 'costas_' + costas.id, nova = ARMA_NOVA.has(costas.id), an = linha * Math.PI / 4;
    const baixo = q === 'agachado' && folhaNova((nova ? folhaDasCostas(nome) : semM ? 'extrasPerto' : 'extras') + 'Agacha');   // de cócoras o tronco se inclina: a arma tem desenho próprio, inclinada junto
    const P = baixo && baixo.col[nome] !== undefined ? baixo : semM && !nova ? folhaNova('extrasPerto') : null;
    if (P && P.col[nome] !== undefined) {   // já na posição certa: falta só a diferença de tamanho do corpo de cada um
      const R = P === baixo ? anc.agachado : ref, d = P.d, k = i => Math.round((cur.cos[i] - R.cos[i]) * d) / d, j = P === baixo && semM && nova ? JUNTO(costas.id) : 0;
      const px = x + k(0) + Math.round(Math.sin(an) * j * 0.9), py = y + k(1) + Math.round(Math.cos(an) * j * 0.45 + j * 0.38); poePeca(cx, P.nome, nome, linha, px, py); brilhaPeca(cx, P.nome, nome, linha, costas.ef, px, py);
    } else {
      const junto = semM ? costas.id === 'arco' ? 17 : JUNTO(costas.id) : 0;
      poe(nome, 'cos', Math.round(Math.sin(an) * junto), Math.round(Math.cos(an) * junto * 0.5));
    }
  }
  const tr = corpo.eq.tronco && ITENS[corpo.eq.tronco.id];
  if (tr && tr.capa && !soCabeca) poe(tr.capa, 'cos');
  if (corpo.eq.cabeca && (!A || emCamadas(corpo))) poe(corpo.eq.cabeca.id, 'cab');
}
const naCadeira = p => p.sentado !== undefined && !p.contratado && p.estado === 'livre' && !p.anda && !p.caido && !p.alvoLuta && Math.abs(p.x - p.banco.x) < 6 && Math.abs(p.y - p.banco.y) < 6;
// a folha própria de quem tem uma (null: usa a comum da raça)
const arteDe = p => p.arte ? ARTE.pede(p.arte, performance.now() / 1000) : null;
// o desenho próprio dele existe e ainda está a caminho? (se o arquivo falhou, vale a folha antiga)
const vemAi = p => p === eu ? HEROI.vindo(corpoEu()) : p.cara ? true : p.nosso ? HEROI.vindo(p.camada) : p.fera in FERA_NOVA || !!p.arte && !arteDe(p) && !ARTE.falhou(p.arte);
let ARTE_T = 0;
const grupoDeLuta = p => { if (p.fera || !p.corpo) return ['corre', 'golpe']; const g = (armaDe(p).classe && golpesDe(armaDe(p)) || {}).forte, q = g ? g.q[0] : 'golpe1'; return ['corre', q.startsWith('estoca') ? 'estoca' : q.startsWith('pancada') ? 'pancada' : armaDe(p).classe === 'arco' ? 'arco' : 'golpe']; };
let CARGA_T = 0;
function preparaArte() {   // uma vez por segundo: chama as folhas de quem está chegando perto e solta as que ficaram para trás
  const t = performance.now() / 1000; if (t - ARTE_T < 1) return; ARTE_T = t;
  for (const b of bandidos) caraDe(b);
  const px = Math.max(1700, VW / 2 + 460), py = Math.max(1300, VH / 2 + 500);
  for (const p of gente) if (p.arte && !p.oculto && !!p.sub === !!eu.sub && Math.abs(p.x - eu.x) < px && Math.abs(p.y - eu.y) < py) {
    ARTE.pede(p.arte, t);
    if (p.equil !== undefined && Math.abs(p.x - eu.x) < 900 && Math.abs(p.y - eu.y) < 700) for (const g of grupoDeLuta(p)) ARTE.parte(p.arte, g, t);   // pode brigar: já traz os golpes da arma dele
  }
  for (const p of gente) if (!p.oculto && p !== eu && !p.nosso && (!p.arte || ARTE.falhou(p.arte)) && Math.abs(p.x - eu.x) < px && Math.abs(p.y - eu.y) < py) void (FOLHA[p.folha] || {}).img;   // quem ainda usa a folha antiga: ela vem antes de a pessoa aparecer
  for (const [x, y] of chaoQueVem().slice(1)) for (const p of gente) if (p.arte && !p.oculto && !!p.sub !== !!eu.sub && Math.abs(p.x - x) < 800 && Math.abs(p.y - y) < 600) {   // do outro lado da porta: quando ela abre, a cara de cada um já está pronta
    ARTE.pede(p.arte, t); if (p.sentado !== undefined) ARTE.pede('sentado/' + p.arte, t);
  }
  FER.chama(gente.filter(p => p.ferida && !p.oculto && !p.caido && !!p.sub === !!eu.sub && Math.abs(p.x - eu.x) < px - 400 && Math.abs(p.y - eu.y) < py - 400)); HEROI.soltaFerido();
  for (const j of NOSSOS) if (!!j.sub === !!eu.sub && Math.abs(j.x - eu.x) < px && Math.abs(j.y - eu.y) < py || PN.quem === j.nosso) { j.visto = t; vesteJoca(j); } else if (t - (j.visto || 0) > 20) HEROI.dispensa(j.nosso);
  for (const p of [...BARBEIROS, ...MECANICOS, ...GENTE_CENA]) if (!p.sub === !eu.sub && Math.abs(p.x - eu.x) < px && Math.abs(p.y - eu.y) < py) { p.visto = t; vesteNpc(p); } else if (t - (p.visto || 0) > 20) HEROI.dispensa(p.nosDe);
  let c = eu.carrega;   // o desenho de carregar chega antes de precisar dele, e sai da memória quando não precisa mais
  if (!c) for (const b of bandidos) if (b.procurado && b.caido && !b.oculto && !!b.sub === !!eu.sub && dist(b, eu) < 900) { CAR.perto(b); c = b; }
  c = CAT.prepara(t, (n, t) => ARTE.pede(n, t)) || c;
  if (c) CARGA_T = t; else if (t - CARGA_T > 20) HEROI.soltaCarga();
  { const f = armaId(eu.corpo) === 'pa' ? 'pa' : M.coisas.some(c => c.usa && Math.abs(c.x - eu.x) < 420 && Math.abs(c.y - eu.y) < 340 && (c.usa === 'veio' || c.usa === 'jaula') && !c.oculto) && tem(eu.corpo, 'picareta') ? 'picareta' : M.coisas.some(c => ['sucata', 'achado'].includes(c.usa) && !c.oculto && Math.abs(c.x - eu.x) < 420 && Math.abs(c.y - eu.y) < 340); CAV.prepara(t, f); CEN.prepara(t, (n, t) => ARTE.pede(n, t)); }
  ARTE.solta(t);
}
function desenhaPessoa(p) {
  if (p.oculto) return;
  if (p.carregado && CAR.desenho(p)) {   // atravessado nos ombros: por cima de quem carrega; de frente, o chapéu fica na frente dele
    const D = CAR.desenho(p), x = Math.round(eu.x), y = Math.round(eu.y), su = CAR.respira(), u = desenhoDe(eu, quadroDe(eu), eu.dir);
    if (TELA.dens === 1) { g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; }
    ARTE.desenha(g, D.A, D.k, x, y - su); g.imageSmoothingEnabled = false;
    if (u && (eu.dir <= 2 || eu.dir >= 6)) desenhaExtras(g, eu.corpo, quadroDe(eu), eu.dir, x, y - su, false, u.A, u.anc, true);
    return;
  }
  if (p.carregado) {   // nas costas de quem carrega: deitado de lado, por cima dos ombros
    const F = FOLHA[p.folha];
    g.save(); g.translate(Math.round(eu.x), Math.round(eu.y) - 118 + (eu.anda ? Math.round(Math.sin(eu.ph * Math.PI / 2)) : 0));
    g.rotate((eu.dir >= 4 ? -1 : 1) * Math.PI / 2); g.scale(0.8, 0.8);   // atravessado nos ombros, cabeça para trás
    const D = desenhoDe(p, 'caido', 0);
    if (D) ARTE.desenha(g, D.A, D.k, F.ox - 81, F.oy - 107); else if (!vemAi(p)) { const qd0 = quadroComRoupa(p.folha, p.roupa || (p.corpo ? trocasDaRoupa(p.corpo) : {}), F.col.caido, 0); g.drawImage(qd0.img, qd0.x, qd0.y, F.fw, F.fh, -81, -107, F.fw, F.fh); }
    g.restore();
    return;
  }
  const F = FOLHA[p.folha], q = quadroDe(p), col = F.col[q] ?? 0;
  const linha = p.caido ? 0 : p.dir, roupa = p.roupa || (p.corpo ? trocasDaRoupa(p.corpo) : {}), D = desenhoDe(p, q, linha), A = D && D.A, kA = D && D.k, vem = !A && vemAi(p), { img, x: qx, y: qy } = A || vem ? {} : quadroComRoupa(p.folha, roupa, col, linha);
  if (p.alto > 0) g.globalAlpha = 1 - p.alto / 340;
  if (!p.some) sombra(p.x, p.y - 1, p.caido ? 40 : 22, 7);
  g.globalAlpha = 1;
  if (vem) return;   // o desenho dele ainda está chegando: nunca a cara antiga no lugar
  if (p.estado === 'rola' && p.ifr > 0) {
    p.ecos = p.ecos || [];
    if (!p.ecos.length || Math.hypot(p.ecos[p.ecos.length - 1].x - p.x, p.ecos[p.ecos.length - 1].y - p.y) > 26) p.ecos.push({ x: p.x, y: p.y, q, linha: p.caido ? 0 : p.dir });
    if (p.ecos.length > 3) p.ecos.shift();
    p.ecos.forEach((e2, i) => { const D2 = A && desenhoDe(p, e2.q, e2.linha); if (D2) { g.globalAlpha = 0.18 + i * 0.1; ARTE.desenha(g, D2.A, D2.k, Math.round(e2.x), Math.round(e2.y)); return; } const o = quadroComRoupa(p.folha, roupa, F.col[e2.q] ?? 0, e2.linha); g.globalAlpha = 0.18 + i * 0.1; g.drawImage(o.img, o.x, o.y, F.fw, F.fh, Math.round(e2.x) - F.ox, Math.round(e2.y) - F.oy, F.fw, F.fh); });
    g.globalAlpha = 0.8;
  } else if (p.ecos) p.ecos = null;
  if ((p.estado === 'dano' || p.estado === 'atordoado') && p.acao && p.acao.t < 0.07) g.filter = 'brightness(2.2)';
  const bob = p.agachado && p.anda ? (Math.floor(p.ph * 2) % 2) : 0;
  const x = Math.round(p.x) + (p.treme && p.estado === 'livre' && Math.floor(G.t * 18) % 2 ? 1 : 0), y = Math.round(p.y - (p.alto || 0)) - bob;   // tremendo de frio
  // parado, respira: o tronco sobe um pixel devagar e as pernas ficam no chão
  const qa = FER.doArmado(q), respira = (q === 'parado' || q !== qa && q.endsWith('0')) && p.estado === 'livre' && !p.caido && Math.sin(G.t * 2.1 + p.x * 0.013) > 0.35 ? 1 : p === eu ? CAR.respira() : 0;
  const afunda = p.anda && p.manca ? p.manca : 0;
  if (A) {
    if (TELA.dens === 1) { g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; }   // no zoom mais longe ela encolhe: média dos pixels, sem chuvisco
    ARTE.desenha(g, A, kA, x, y, afunda || -respira); g.imageSmoothingEnabled = false;
  } else if (afunda) {   // mancando: as pernas no lugar, o tronco desce um pouco
    const cint = F.oy - 74;
    g.drawImage(img, qx, qy + cint, F.fw, F.fh - cint, x - F.ox, y - F.oy + cint, F.fw, F.fh - cint);
    g.drawImage(img, qx, qy, F.fw, cint + afunda, x - F.ox, y - F.oy + afunda, F.fw, cint + afunda);
  } else if (respira) {
    const cint = F.oy - 74;   // a linha da cintura: em cima dela, uma linha repete para não abrir fresta
    g.drawImage(img, qx, qy + cint - 1, F.fw, F.fh - cint + 1, x - F.ox, y - F.oy + cint - 1, F.fw, F.fh - cint + 1);
    g.drawImage(img, qx, qy, F.fw, cint, x - F.ox, y - F.oy - 1, F.fw, cint);
  } else g.drawImage(img, qx, qy, F.fw, F.fh, x - F.ox, y - F.oy, F.fw, F.fh);
  const virado = !!(A && A.vira), lw = virado ? (8 - linha) % 8 : linha;   // sem o braço direito, o corpo é desenhado espelhado: o que ele segura vira junto
  if (virado) { g.save(); g.translate(2 * x, 0); g.scale(-1, 1); }
  const cav = (p === eu || p.gesto) && CAV.ferramenta(q), id = cav ? cav + '_cava' : p.estado === 'minera' ? 'picareta' : p.corpo && armaId(p.corpo), AI = id && (ARMA_IMG[id] || folhaNova(id)), naMao = AI && AI.col[qa] !== undefined && !p.caido && !(id === 'besta' && q === 'agachado' && p.estado !== 'arma') && !(p === eu && UTI.voando()) && !MEMB.semMaos(p);
  const mao = D ? D.anc.mao : [0, 0];
  if (p.corpo && escudoNoBraco(p.corpo) && folhaNova('escudo') && folhaNova('escudo').col[qa] !== undefined) {   // no braço esquerdo, por baixo da arma; visto de costas, a mochila vem por cima
    poePeca(g, 'escudo', qa, lw, x + mao[0], y - respira + afunda + mao[1]);
    if (emCamadas(p.corpo) && lw >= 3 && lw <= 5 && !p.caido && p.corpo.eq.mochila) { const M2 = HEROI.soCamada(p === eu ? corpoEu() : p.camada || p.folha, MOCHILA_DE(p.corpo), q, lw, p.nosso || 'eu'); if (M2) ARTE.desenha(g, M2, M2.k, x, y, afunda || -respira); }
  }
  if (naMao) { poePeca(g, id, qa, lw, x + mao[0], y + afunda + mao[1]);
    const a1 = !cav && p.corpo && p.corpo.eq.arma1, enc = a1 && a1.enc, ban = a1 && a1.id === id && a1.ef, N = (enc || ban) && NITIDA[id], q0 = N && N.q[lw + ',' + N.col[qa]];   // os encaixes: anéis na cor de cada peça
    if (q0) { const NQ = { img: N.img, r: q0, dx: (q0[4] - N.ox) / N.d, dy: (q0[5] - N.oy) / N.d, w: q0[2] / N.d, h: q0[3] / N.d }; if (ban) TEM.brilha(g, NQ, id + lw + ',' + qa, ban, x + mao[0], y + afunda + mao[1]); if (enc) SOLO.pintaEncaixe(g, NQ, id + lw + ',' + qa, enc, x + mao[0], y + afunda + mao[1]); } }
  if (p.corpo) desenhaExtras(g, p.corpo, q, lw, x, y - respira + afunda, cav ? armaId(p.corpo) === cav : naMao, A, D && D.anc);
  if (virado) g.restore();
  if (!A && p.cicatriz && !p.caido) riscoNoRosto(p, q, linha, x, y - respira + afunda, F);
  g.globalAlpha = 1; g.filter = 'none';
  const topo = p.fera && A ? (A.oy - kA[5]) / A.d + 14 : 178;   // bicho: na altura dele
  if (p.viu > 0) {
    const yy = Math.round(p.y) - topo - 12 - Math.round(Math.sin(G.t * 20) * 2);
    g.fillStyle = '#1c130b'; g.fillRect(x - 4, yy - 2, 8, 22); g.fillStyle = '#ffd860'; g.fillRect(x - 2, yy, 4, 12); g.fillRect(x - 2, yy + 14, 4, 4);
  }
  if (p.inimigo && !p.caido && (p.vida < 1 || eu.trava === p)) {   // barra de vida (sem número) de quem você enfrenta
    const w = p.chefe ? 70 : 48, yy = Math.round(p.y) - Math.round(topo);
    g.fillStyle = 'rgba(20,12,8,.8)'; g.fillRect(x - w / 2 - 1, yy - 1, w + 2, 6);
    g.fillStyle = '#b8402e'; g.fillRect(x - w / 2, yy, Math.round(w * clamp(p.vida, 0, 1)), 4);
    if (p.aberto > 0) { g.fillStyle = '#ffd860'; g.fillRect(x - w / 2, yy + 5, w, 1); }
  }
  if (eu.estado === 'puxa' && !p.caido && p !== eu && (eu.trava ? eu.trava === p : (p.inimigo || p.fera) && alvoNoRumo() === p)) {   // quatro cantos que fecham com a corda: dourados quando está cheia
    const k = eu.acao.puxa, yy = Math.round(p.y) - (p.fera && A ? Math.round(topo * 0.5) : 100), r = Math.round(44 - 22 * k), c = k >= 1 ? '#ffd23c' : '#fff2cc';
    for (const [w, cor] of [[4, '#1c130b'], [2, c]]) { g.strokeStyle = cor; g.lineWidth = w; g.beginPath(); for (const [i, j] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { g.moveTo(x + i * r, yy + j * (r - 9)); g.lineTo(x + i * r, yy + j * r); g.lineTo(x + i * (r - 9), yy + j * r); } g.stroke(); }
  }
  if (eu.trava === p) {   // losango de mira
    const yy = Math.round(p.y) - (p.fera && A ? Math.round(topo * 0.5) : 100), s = 6 + Math.round(Math.sin(G.t * 6));
    g.fillStyle = '#fff2cc';
    for (let i = -s; i <= s; i++) { const w = s - Math.abs(i); g.fillRect(x - w, yy + i, w * 2 + 1, 1); }
    g.fillStyle = '#b8402e';
    for (let i = -s + 2; i <= s - 2; i++) { const w = s - 2 - Math.abs(i); g.fillRect(x - w, yy + i, w * 2 + 1, 1); }
  }
}
// v55: a cicatriz de quem fugiu de você: um risco no rosto, achado pelo topo da cabeça em cada quadro (só de frente e de lado)
const ROSTO = {};
function riscoNoRosto(p, q, linha, x, y, F) {
  if (linha > 2 && linha < 6) return;   // de costas não se vê
  const k = p.folha + q + linha; let r = ROSTO[k]; if (!r && F.img === VAZIO) return;
  if (!r) {
    const c = document.createElement('canvas'); c.width = F.fw; c.height = F.fh; const cg = c.getContext('2d', { willReadFrequently: true });
    cg.drawImage(F.img, (F.col[q] ?? 0) * F.fw, linha * F.fh, F.fw, F.fh, 0, 0, F.fw, F.fh); const d = cg.getImageData(0, 0, F.fw, F.fh).data; r = ROSTO[k] = { x: F.ox, y: 0 };
    for (let yy = 0; yy < F.fh && !r.y; yy++) { let s = 0, n = 0; for (let xx = 0; xx < F.fw; xx++) if (d[(yy * F.fw + xx) * 4 + 3] > 200) { s += xx; n++; } if (n >= 6) { r.x = Math.round(s / n); r.y = yy; } }
  }
  const lado = [0, 6, 9, 0, 0, 0, -9, -6][linha], rx = x - F.ox + r.x + lado, ry = y - F.oy + r.y + 19;
  g.fillStyle = '#7e1f18'; for (let i = 0; i < 7; i++) g.fillRect(rx + 4 - i, ry + i, 2, 1);
  g.fillStyle = '#d88a72'; g.fillRect(rx + 2, ry + 3, 1, 1);
}
function desenhaFogo(c) {
  const x = c.x, y = c.y - 22, t = G.t;
  const cores = ['#7a1e0c', '#c8461a', '#f08a24', '#ffd25a', '#fff2b0'];
  for (let i = 0; i < 14; i++) {
    const a = i * 1.7 + t * 9, h = 18 + Math.sin(a) * 8 + (i % 3) * 6, w = 4 + (i % 2) * 2, ox = Math.round(Math.sin(i * 2.3) * 12);
    for (let k = 0; k < 5; k++) {
      const hh = Math.round(h * (1 - k * 0.18)), ww = Math.max(1, w - k);
      g.fillStyle = cores[k]; g.fillRect(x + ox - (ww >> 1) + Math.round(Math.sin(a + k) * 2), y - hh, ww, Math.round(hh * 0.55));
    }
  }
  if (R() < 0.3 * Math.min(1, SUAVE.med * 60)) G.poeira.push({ x: x + entre(-10, 10), y: y - 20, vx: entre(-10, 10), vy: entre(-60, -30), t: 0, v: entre(0.5, 1), tam: 1, c: [255, 200, 90] });
}
function desenhaChao(ox, oy) {
  const h = hora(), k = OPC.calor && h > 10.5 && h < 15.5 ? Math.min(1, (h - 10.5) / 1.2, (15.5 - h) / 1.2) : 0;
  if (k <= 0) { M.chao.desenha(g, ox, oy, VW, VH, 0, 0); return; }
  const alto = Math.floor(VH * 0.45);
  M.chao.desenha(g, ox, oy + alto, VW, VH - alto, 0, alto);
  for (let y = 0; y < alto; y += 4) {   // o longe ondula no calor
    const o = Math.round(Math.sin(y * 0.11 + G.t * 3.2) * 2 * (1 - y / alto) * k);
    M.chao.desenha(g, ox + 2 - o, oy + y, VW, 4, 0, y);
  }
}
// 24/12/2026: as prateleiras mostram o estoque de verdade (a pele de muda do Tesh só aparece para quem é de confiança)
const VIT = criaVitrine({ G, extra: k => DON.extra(k), esconde: (loja, id) => id === 'casacoMuda' && loja === 'fendas' && G.fendas.conf < 0.6 });
// uma peça do cenário no chão: a nítida, se já chegou, ou a pequena
// o que passa na sua frente e esconde você fica meio transparente enquanto você está atrás
function tapando(c) {
  const h = c.img ? c.img.height : 0, w = c.img ? c.img.width : 0; let quer = 1;
  if (h >= 130 && w >= 90 && c.y > eu.y && !eu.oculto && !c.expoe) { const x = eu.x - (c.x - c.ox), y = eu.y - 70 - (c.y - c.oy); if (x > w * 0.06 && x < w * 0.94 && y > h * 0.04 && y < h) quer = 0.42; }
  if (quer === 1 && !c.some) return 1;
  const v = c.some = (c.some || 0) + ((1 - quer) - (c.some || 0)) * 0.16; if (quer === 1 && v < 0.02) c.some = 0;
  return 1 - v;
}
function poeCoisa(c, img = c.img) {
  const N = NIT.da(img), im = img === c.img ? IMS.vento(c, N) : N ? N.img : img;
  if (N) g.drawImage(im, c.x - N.ox, c.y - N.oy, N.w, N.h); else g.drawImage(im, c.x - c.ox, c.y - c.oy);
  if (c.expoe) { const v = VIT.da(c); if (v) g.drawImage(v, c.x - c.ox, c.y - c.oy); }   // a mercadoria na prateleira
}
function desenha() {
  NO_PASSO.n++; HEROI.novoQuadro();
  preparaArte(); NIT.passo(M.coisas, cam, VW, VH, DUN.solta());
  if (G.modo === 'inicio') {   // no título, a câmera passeia devagar pelo deserto
    const t = performance.now() / 1000;
    cam.x = clamp(LUGAR.poco.x + 600 + Math.sin(t * 0.021) * 900 - VW / 2, 0, MW - VW); cam.y = clamp(LUGAR.poco.y + Math.sin(t * 0.013 + 1) * 700 - VH / 2, 0, MH - VH);
  }
  const tr = G.tremor && OPC.tremor ? (R() - 0.5) * 6 * G.tremor / 0.3 : 0, tv = G.tremor && OPC.tremor ? (R() - 0.5) * 4 * G.tremor / 0.3 : 0;
  const ox = Math.round(cam.x + tr + G.kick.x), oy = Math.round(cam.y + tv + G.kick.y);
  desenhaChao(ox, oy);
  g.save(); g.translate(-ox, -oy);
  const visivel = c => { const v = c.vao || 0; return c.x > ox - 420 - v && c.x < ox + VW + 420 + v && c.y > oy - 60 - (v && 160) && c.y < oy + VH + 340 + v; };
  desenhaRastros(visivel); SOLO.desenhaChao(g, visivel);
  for (const p of G.pegadas) {
    if (!visivel(p)) continue;
    const k = 1 - p.t / 70, x = Math.round(p.x), y = Math.round(p.y);
    g.globalAlpha = 0.5 * k;
    g.fillStyle = p.sal ? '#a8a294' : `rgb(${(p.cor || AREIA)[0].join(',')})`;
    if (p.risco) { const dx = Math.round(Math.sin(p.ang) * 5); g.fillRect(x - 2 - Math.min(0, dx), y, Math.abs(dx) + 4, 2); }
    else { g.fillRect(x - 2, y - 1, 4, 3); g.fillRect(x - 1, y - 2, 2, 1); }
    g.globalAlpha = 0.35 * k; g.fillStyle = p.sal ? '#ffffff' : `rgb(${(p.cor || AREIA)[4].join(',')})`;
    if (!p.risco) g.fillRect(x - 2 - Math.round(Math.sin(p.ang) * 2), y + 2, 4, 1);
  }
  g.globalAlpha = 1;
  desenhaSemVoce(visivel); DUN.desenhaChao(g);
  g.save(); g.translate(ox, oy); desenhaMiragem(ox, oy); g.restore();
  for (const s of G.sangue) { g.fillStyle = s.oleo ? (s.t < 6 ? '#241e1a' : '#3a3028') : s.t < 6 ? '#7a1a12' : '#6a2a1a'; g.fillRect(Math.round(s.x), Math.round(s.y), s.tam + 1, s.tam); }
  for (const c of M.coisas) if (visivel(c) && c.tipo === 'peca') {
    if (c.chao && !c.oculto) poeCoisa(c);
    else if (!c.oculto && !c.semSombra && !['onibus', 'cisterna', 'ossada', 'lampiao'].includes(c.nome)) { const pe = peDaPeca(c), rx = Math.max(8, pe.w * 0.6); sombra(c.x + pe.dx, c.y - 2, rx, Math.min(rx * 0.26, 34)); }
  }
  sombra(LUGAR.onibus.x + 10, LUGAR.onibus.y + 6, 270, 46); sombra(LUGAR.cisterna.x - 10, LUGAR.cisterna.y, 150, 40);
  const S = OPC.sombras !== false && !eu.sub && solAgora();
  if (S) {   // sombras compridas: as coisas e as pessoas (de dia; somem à noite)
    for (const c of M.coisas) if (c.tipo === 'peca' && !c.chao && !c.oculto && !c.semSombra && visivel(c) && c.img) {
      const f = c.nome === 'arvore_mae' ? clamp(-0.15 / S.sy, 0.35, 1.2) : Math.min(1, 220 / Math.max(1, c.oy)), N = NIT.da(c.img);
      if (N) sombraLonga(S, N.sil, 0, 0, N.sil.width, N.sil.height, c.x, c.y, N.ox, N.oy, f, 0.5); else sombraLonga(S, c.img, 0, 0, c.img.width, c.img.height, c.x, c.y, c.ox, c.oy, f);
    }
    for (const p of gente) if (!p.oculto && (!p.carregado || CAR.desenho(p)) && visivel(p) && !VER.some(p)) {
      const F = FOLHA[p.folha], q = quadroDe(p), col = F.col[q] ?? 0, linha = p.caido || p.apagado ? 0 : p.dir;
      const D = desenhoDe(p, q, linha), A = D && D.A, k = D && D.k;
      if (k) { sombraLonga(S, k.img || A.img, k[0], k[1], k[2], k[3], p.x, p.y, (A.ox - k[4]) / A.d, (A.oy - k[5]) / A.d, 1, A.d, k.vira); continue; }
      if (!vemAi(p)) sombraLonga(S, F.img, col * F.fw, linha * F.fh, F.fw, F.fh, p.x, p.y, F.ox, F.oy);
    }
  }
  for (const c of G.noChao) if (visivel(c)) {
    const ic = ICONE[c.id] || ICONE.sucata, iw = ic.width, ih = ic.height;
    sombra(c.x, c.y, Math.max(10, iw * 0.4), 3); g.drawImage(ic, Math.round(c.x - iw / 2), Math.round(c.y - ih + 4));
    if (c.it && c.it.rar && Math.sin(G.t * 3 + c.x) > 0.6) { g.fillStyle = ['', '#9fd07e', '#8cc0f0', '#ffd86a'][c.it.rar]; const k = Math.round(Math.sin(G.t * 9) * 3); g.fillRect(Math.round(c.x) + k, Math.round(c.y) - 20 - k, 2, 2); g.fillRect(Math.round(c.x) - 6 - k, Math.round(c.y) - 10, 2, 2); }
  }
  const lista = M.coisas.filter(c => c.tipo === 'peca' && !c.chao && !c.oculto && visivel(c));
  for (const p of gente) if (!p.oculto && visivel(p) && !VER.some(p)) lista.push(p);
  for (const c of CALANGOS) if (c.vivo && visivel(c)) lista.push({ calango: c, y: c.y, x: c.x });
  for (const c of G.carcacas || []) if (!!c.sub === !!eu.sub && visivel(c)) lista.push({ carcaca: c, y: c.y - 20, x: c.x });
  if (!eu.sub) for (const a of G.achados || []) if (visivel(a) && cofreVisivel(a)) lista.push({ achado: a, y: a.y - 4, x: a.x });
  if (!eu.sub && VIAGEM.acampa && visivel(VIAGEM.acampa)) lista.push({ acamp: VIAGEM.acampa, y: VIAGEM.acampa.y, x: VIAGEM.acampa.x });
  if (!eu.sub) {   // v54: as fogueiras das caravanas e o que sobrou das que não chegaram
    for (const a of EST.fogos()) if (visivel(a)) lista.push({ acamp: a, y: a.y, x: a.x });
    for (const d of G.estradas.destrocos) if (visivel(d)) lista.push({ destroco: d, y: d.y, x: d.x });
  }
  lista.push(...UTI.lista(visivel), ...SOLO.lista(visivel));
  const lombo = DUN.lombo(); if (lombo) lista.push(lombo);   // v64: o bicho das Dunas entra na fila: quem está mais perto da câmera aparece na frente dele
  { const e = CEN.elo(); if (e) { const [a, p] = e; lista.push({ x: p.x, y: p.y, ordem: Math.max(Math.min(a.y, p.y) + 0.5, Math.max(a.y, p.y) - 0.5), elo: g => CAT.linha(g, { x: a.x - Math.sin(a.ang) * 8, y: a.y - 66 }, { x: p.x + Math.sin(p.ang) * 9, y: p.y - 70 + Math.max(0, Math.cos(p.ang)) * 4 }, 'algemas') }); } }
  { const e = CAT.elo(); if (e) lista.push(e); }   // a corrente fica entre os dois: atrás de quem está na frente
  lista.sort((a, b) => (a.ordem ?? a.y) - (b.ordem ?? b.y));
  for (const c of lista) {
    if (c.duna === 'lombo') { DUN.desenha(g); continue; }
    if (c.elo) { c.elo(g); continue; }
    if (c.folha) { desenhaPessoa(c); if (c.preso) gradesDaJaula(c.jaula); else if (c === eu && DES.preso()) gradesDaJaula(DES.jaulas[DES.preso().onde]); continue; }
    if (c.uti) { UTI.peca(g, c); continue; }
    if (c.calango) { desenhaCalango(c.calango); continue; }
    if (c.carcaca) { desenhaCarcaca(c.carcaca); continue; }
    if (c.achado) { desenhaAchado(c.achado); continue; }
    if (c.acamp) { desenhaAcampamento(c.acamp); continue; }
    if (c.destroco) { const p = cen.pecas.destroco; g.drawImage(IMG.destroco, Math.round(c.x - p.pe[0]), Math.round(c.y - p.pe[1])); continue; }
    const apagado = c.usa === 'sucata' && c.vazioDia >= 0 || c.usa === 'veio' && c.min === 'sal' && c.carga <= 0;
    if (apagado) { if (c.usa === 'sucata') g.globalAlpha = 0.6; else { g.globalAlpha = 0.75; g.filter = 'saturate(.5) brightness(.9)'; } }
    const tapa = tapando(c); if (tapa < 1) g.globalAlpha *= tapa;
    poeCoisa(c, c.usa === 'veio' && c.carga <= 0 && c.nome !== 'parede_rosa' ? IMG[MINERIO[c.min].vazio] : c.img);
    g.globalAlpha = 1; g.filter = 'none';
    if (c.fogo) desenhaFogo(c);
  }
  if (BAS.encaixando()) BAS.fantasma(g);
  else if (G.monta) {   // onde a fogueira vai ficar: clara se dá, avermelhada se não dá
    const m = G.monta, im = IMG.fogueira, p = cen.pecas.fogueira;
    g.globalAlpha = 0.55 + Math.sin(G.t * 6) * 0.15; if (!m.ok) g.filter = 'sepia(1) saturate(4) hue-rotate(-40deg)';
    g.drawImage(im, Math.round(m.x - p.pe[0]), Math.round(m.y - p.pe[1])); g.globalAlpha = 1; g.filter = 'none';
  }
  UTI.desenha(g);
  for (const f of G.flechas) if (!f.tiro) {   // flecha voando na altura do peito
    const x = Math.round(f.x), y = Math.round(f.y) - 96, d = Math.hypot(f.vx, f.vy) || 1, ux = f.vx / d, uy = f.vy / d;
    g.strokeStyle = '#1c130b'; g.lineWidth = 3; g.beginPath(); g.moveTo(x - ux * 16, y - uy * 16); g.lineTo(x + ux * 4, y + uy * 4); g.stroke();
    g.strokeStyle = '#c8a46a'; g.lineWidth = 1; g.beginPath(); g.moveTo(x - ux * 16, y - uy * 16); g.lineTo(x + ux * 4, y + uy * 4); g.stroke();
    if (f.fogo) { for (const [r, c] of [[4, '#c8401e'], [3, '#ff9a2c'], [1, '#ffe89a']]) { g.fillStyle = c; g.beginPath(); g.arc(x + ux * 5 - ux * (4 - r) + Math.sin(G.t * 40) * 0.8, y + uy * 5, r + 0.5, 0, 6.3); g.fill(); } if (R() < 0.5 && G.parada <= 0) G.poeira.push({ x, y, vx: 0, vy: -14, t: 0, v: 0.35, tam: 2, c: COR_EF.fogo }); continue; }
    g.fillStyle = f.fura < 1 ? '#aeb8c4' : '#d8d8d0'; g.fillRect(x + Math.round(ux * 3) - 1, y + Math.round(uy * 3) - 1, 3, 3);
  }
  for (const p of G.poeira) { g.globalAlpha = 1 - p.t / p.v; g.fillStyle = `rgb(${p.c.join(',')})`; g.fillRect(Math.round(p.x), Math.round(p.y), p.tam, p.tam); }
  for (const p of gente) if (p.estado === 'golpe' && p.acao && p.acao.rastro && p.acao.rastro.length > 1 && naTela(p)) {
    const pts = p.acao.rastro, ar = armaDe(p), cor = ar.ef ? EFEITOS[ar.ef].cor : '#fff4dc';
    g.lineCap = 'round';
    for (const passe of [0, 1]) for (let i = 1; i < pts.length; i++) {   // primeiro um brilho largo e fraco, depois o fio claro
      const a = pts[i - 1], b = pts[i], k = 1 - b.t / 0.2, cauda = i / pts.length;
      if (k <= 0) continue;
      g.globalAlpha = passe ? k * 0.95 : k * 0.28; g.strokeStyle = passe ? '#fffaf0' : cor;
      g.lineWidth = passe ? Math.max(1, Math.round(1 + 3 * k * cauda)) : Math.round(4 + 9 * k * cauda);
      g.beginPath(); g.moveTo(Math.round(a.x), Math.round(a.y)); g.lineTo(Math.round(b.x), Math.round(b.y)); g.stroke();
    }
    g.lineCap = 'butt';
  }
  g.globalAlpha = 1;
  desenhaUrubus(ox, oy);
  desenhaBalao();
  CAN.desenha(g); COB.desenha(g); VID.desenha(g); CIN.desenha(g, ox, oy, VW, VH); VER.desenha(g, visivel);
  for (const a of G.aneis) {   // anel de impacto que se abre (aparo, guarda quebrada, crítico)
    const k = a.t / a.v, r = a.raio * (0.3 + k * 0.9);
    g.globalAlpha = (1 - k) * 0.9; g.strokeStyle = a.cor; g.lineWidth = Math.max(1, Math.round(4 * (1 - k)));
    g.beginPath(); g.ellipse(Math.round(a.x), Math.round(a.y), r, r * 0.62, 0, 0, 6.283); g.stroke();
  }
  g.globalAlpha = 1;
  for (const z of G.zzz) {   // um "z" pequeno subindo de quem ronca
    const x = Math.round(z.x + Math.sin(z.t * 2) * 6 + z.t * 8), y = Math.round(z.y - z.t * 22), k = z.t < 2 ? 1 : (2.4 - z.t) / 0.4, s = 3 + Math.round(z.t);
    g.globalAlpha = 0.8 * k; g.fillStyle = '#e8e0d0';
    g.fillRect(x, y, s, 1); g.fillRect(x, y + s, s, 1); for (let i = 0; i <= s; i++) g.fillRect(x + s - i, y + i, 1, 1);
  }
  g.globalAlpha = 1;
  for (const f of G.faiscas) { g.globalAlpha = 1 - f.t / f.v; g.fillStyle = f.c; g.fillRect(Math.round(f.x), Math.round(f.y), 2, 2); }
  g.globalAlpha = 1;
  for (const b of G.brilhos) {
    const k = 1 - Math.abs(b.t / b.v * 2 - 1), x = Math.round(b.x), y = Math.round(b.y), n = Math.round(1 + k * (b.arma ? 6 : 3));
    g.fillStyle = '#fff6d8'; g.fillRect(x, y - n, 1, n * 2 + 1); g.fillRect(x - n, y, n * 2 + 1, 1);
    g.fillStyle = b.aviso ? '#ff7a4a' : '#ffd860'; g.fillRect(x - 1, y - 1, 3, 3); g.fillStyle = '#ffffff'; g.fillRect(x, y, 1, 1);
  }
  if (['cata', 'enfaixa', 'minera', 'abre', 'furta', 'assa', 'bebe', 'come'].includes(eu.estado) || CAV.gesto()) {
    const a = eu.acao, k = eu.estado === 'minera' ? a.t / MINERIO[a.c.min].tempo : a.t / a.dur, x = a.c ? a.c.x : eu.x, y = (a.c ? a.c.y : eu.y) - (a.c ? 110 : 190);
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
  desenhaAves(ox, oy);
  luzDoDia(ox, oy);
  desenhaOlhos(ox, oy);
  desenhaTormenta(ox, oy);
  if (G.modo === 'jogo') { VID.ceu(g, ox, oy, VW, VH); VER.desenhaCeu(g, ox, oy, VW, VH); DUN.desenhaCeu(g, ox, oy, VW, VH); NOR.desenhaCeu(g, ox, oy, VW, VH); }
  g.fillStyle = `rgba(${noBrancoVivo(eu) ? '255,255,252' : AREIA[4].join(',')}, ${(noBrancoVivo(eu) ? 0.8 : 0.45) * (1 - escuridao() * 0.8)})`;
  if (!eu.sub) for (const a of G.areiaVento) {
    const x = Math.round((a.x - ox * 0.3) % 2000 + 2000) % 2000 - 100, y = Math.round((a.y - oy * 0.3) % 1200 + 1200) % 1200 - 60;
    for (let X = x; X < VW; X += 2000) for (let Y = y; Y < VH; Y += 1200) g.fillRect(X, Y, Math.round(a.c), 1);
  }
  if (G.modo === 'jogo') UTI.aro(g, VW, VH);
  if (G.ofusca > 0.03 && G.modo === 'jogo' && !eu.sub) {   // v53: o clarão come as beiradas da vista
    const k = G.ofusca * (0.94 + 0.06 * Math.sin(G.t * 1.7));
    const gr = g.createRadialGradient(VW / 2, VH / 2, VH * (0.42 - 0.2 * k), VW / 2, VH / 2, VH * 0.95);
    gr.addColorStop(0, `rgba(255,253,244,${0.1 * k})`); gr.addColorStop(0.55, `rgba(255,253,244,${0.5 * k})`); gr.addColorStop(1, `rgba(255,253,244,${0.88 * k})`);
    g.fillStyle = gr; g.fillRect(0, 0, VW, VH);
  }
  if (eu.ferida.cabeca > 0.4 && G.modo === 'jogo') {
    const k = Math.min(1, (eu.ferida.cabeca - 0.4) / 0.5);
    const gr = g.createRadialGradient(VW / 2, VH / 2, VH * (0.45 - k * 0.15), VW / 2, VH / 2, VH * 0.8);
    gr.addColorStop(0, 'rgba(10,6,4,0)'); gr.addColorStop(1, `rgba(10,6,4,${0.35 + 0.4 * k})`);
    g.fillStyle = gr; g.fillRect(0, 0, VW, VH);
  }
  if (eu.vida < 0.4 && G.modo === 'jogo') {
    const k = (0.4 - eu.vida) / 0.4 * (0.6 + 0.4 * Math.sin(G.t * 5));
    const gr = g.createRadialGradient(VW / 2, VH / 2, VH * 0.3, VW / 2, VH / 2, VH * 0.85);
    gr.addColorStop(0, 'rgba(120,0,0,0)'); gr.addColorStop(1, `rgba(120,0,0,${0.55 * k})`);
    g.fillStyle = gr; g.fillRect(0, 0, VW, VH);
  }
  if (G.flash > 0) { g.fillStyle = `rgba(255,240,210,${Math.min(0.6, G.flash)})`; g.fillRect(0, 0, VW, VH); }
  if (G.modo === 'jogo') hud();
}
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
  if (esc > 0.15) for (const c of M.lampioes) l.push({ x: c.x + (c.dl ? c.dl[0] : 29), y: c.y + (c.dl ? c.dl[1] : -126), h: c.dl ? -c.dl[1] : 126, r: c.raioLuz || 230, cor: [255, 190, 90], chama: true });
  const pisca = 1 + Math.sin(G.t * 13) * 0.04 + (R() - 0.5) * 0.05;
  if (esc > 0.15) { l.push({ x: BAR.x - 60, y: BAR.y - 20, r: 300, cor: [255, 180, 90], chama: true }, { x: BAR.x + 110, y: BAR.y + 20, r: 260, cor: [255, 180, 90], chama: true }); }
  SOLO.luzes(l);
  for (const f of M.fogos) if (f.fogo !== false) l.push({ x: f.x, y: f.y - 30, r: (f.r || 320) * pisca, r0: f.r || 320, h: 30, cor: [255, 140, 50] });
  if (eu.corpo.lampiaoAceso && tem(eu.corpo, 'lampiao') && !eu.caido) l.push({ x: eu.x + 14, y: eu.y - 90, r: NOR.raio(), h: 90, mao: true, cor: [255, 210, 120] });
  NOR.luzes(l); COB.luzes(l); VPE.luzes(l); VID.luzes(l);
  if (!eu.sub) { luzesViajantes(l, esc); EST.luzes(l, esc); DON.luzes(l, esc); CIN.luzes(l); ARC.luzes(l); VER.luzes(l); BAS.luzes(l); COMC.luzes(l); }
  else if ((casaEm(eu.x, eu.y) || {}).id === 'gruta') { const [gx, gy, gw] = CASA('gruta').sala; l.push({ x: gx + gw / 2 + 120, y: gy + 300, r: (G.fendas.canta ? 620 : 400) + 20 * Math.sin(G.t * 0.9), cor: [90, 180, 210] }); }
  return l;
}
const luzesNaTela = (ox, oy) => luzes().filter(z => z.x + z.r > ox && z.x - z.r < ox + VW && z.y + z.r > oy && z.y - z.r < oy + VH);
function luzDoDia(ox, oy) {
  const c = eu.sub && NOR.dentro() ? NOR.cor() : eu.sub && COB.dentro() ? COB.cor() : eu.sub && VID.grande() ? VID.cor().slice() : eu.sub ? (casaEm(eu.x, eu.y) ? (casaEm(eu.x, eu.y).id === 'gruta' ? [168, 196, 214] : [236, 214, 186]) : [150, 128, 112]) : corDoCeu(hora()), esc = escuridao();
  if (G.amarelo && !eu.sub) { const k = 0.55 * G.amarelo; for (let i = 0; i < 3; i++) c[i] = Math.round(c[i] * (1 - k + k * [1, 0.86, 0.58][i])); }   // v58: a véspera da tempestade é amarela
  const L = luzesNaTela(ox, oy);
  if (c.some(v => v < 255)) {
    // v58: perto do fogo a cor da noite dá lugar à cor da chama; onde não há luz fica exatamente como antes
    g.globalCompositeOperation = 'multiply';
    if (esc > 0.02 && L.length) {
      const w = luzQ.width, h = luzQ.height;
      lg.globalCompositeOperation = 'source-over'; lg.fillStyle = `rgb(${c.join(',')})`; lg.fillRect(0, 0, w, h); lg.globalCompositeOperation = 'lighter';
      for (const z of L) {
        const x = (z.x - ox) / 4, y = (z.y - oy) / 4, r = z.r / 4, d = z.cor.map((v, i) => Math.max(0, Math.round((255 - (255 - v) * 0.4 - c[i]) * 0.45)));
        const gr = lg.createRadialGradient(x, y, 0, x, y, r);
        gr.addColorStop(0, `rgba(${d.join(',')},1)`); gr.addColorStop(0.5, `rgba(${d.join(',')},.6)`); gr.addColorStop(1, `rgba(${d.join(',')},0)`);
        lg.fillStyle = gr; lg.fillRect(Math.floor(x - r), Math.floor(y - r), Math.ceil(r * 2) + 1, Math.ceil(r * 2) + 1);
      }
      g.imageSmoothingEnabled = false; g.drawImage(luzQ, 0, 0, w * 4, h * 4);
    } else { g.fillStyle = `rgb(${c.join(',')})`; g.fillRect(0, 0, VW, VH); }
    g.globalCompositeOperation = 'source-over';
  }
  if (esc > 0.02) {
    const w = noite.width, h = noite.height;
    ng.globalCompositeOperation = 'source-over'; ng.clearRect(0, 0, w, h);
    ng.fillStyle = `rgba(6, 8, 24, ${0.8 * esc * (eu.sub ? NOR.breu() : 1 - 0.3 * luar())})`; ng.fillRect(0, 0, w, h);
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
// HUD em pixel art, com moldura de madeira como a dos menus. Fica do mesmo tamanho na tela em qualquer zoom.
const HC = { borda: '#140d08', madeira: '#6e4e2e', luz: '#b08a56', trilho: '#241810' };
function moldura(x, y, w, h) {   // retângulo de cantos cortados, madeira por fora e trilho escuro por dentro
  g.fillStyle = HC.borda; g.fillRect(x + 1, y, w - 2, h); g.fillRect(x, y + 1, w, h - 2);
  g.fillStyle = HC.madeira; g.fillRect(x + 1, y + 1, w - 2, h - 2);
  g.fillStyle = HC.luz; g.fillRect(x + 2, y + 1, w - 4, 1);
  g.fillStyle = HC.trilho; g.fillRect(x + 2, y + 2, w - 4, h - 4);
}
function barra(x, y, w, h, k, cor, rastro = 0) {
  moldura(x, y, w, h);
  const iw = w - 4, ih = h - 4, fw = Math.round(iw * clamp(k, 0, 1));
  if (rastro > k) { g.fillStyle = '#e8d2a0'; g.fillRect(x + 2, y + 2, Math.round(iw * clamp(rastro, 0, 1)), ih); }   // o que acabou de perder
  g.fillStyle = cor; g.fillRect(x + 2, y + 2, fw, ih);
  g.fillStyle = 'rgba(255,255,255,.3)'; g.fillRect(x + 2, y + 2, fw, 1);
  g.fillStyle = 'rgba(0,0,0,.28)'; g.fillRect(x + 2, y + 1 + ih, fw, 1);
  g.fillStyle = 'rgba(0,0,0,.4)'; for (let i = 1; i < 4; i++) g.fillRect(x + 2 + Math.round(iw * i / 4), y + 2, 1, ih);   // marcas de quarto em quarto
}
const roda = (x, y, r, cor) => { g.fillStyle = cor; g.beginPath(); g.arc(x, y, r, 0, 6.283); g.fill(); };
function medalha(x, y, r) { roda(x, y, r + 1, HC.borda); roda(x, y, r, HC.madeira); roda(x, y - 0.5, r - 1, HC.luz); roda(x, y, r - 1, HC.madeira); roda(x, y, r - 2.5, HC.trilho); }
// mostrador redondo: o arco em volta enche e esvazia; pisca quando está no fim
function mostrador(x, y, k, cor, icone, partes = 0) {
  medalha(x, y, 11);
  g.lineWidth = 2.5; g.strokeStyle = 'rgba(0,0,0,.45)'; g.beginPath(); g.arc(x, y, 9, 0, 6.283); g.stroke();
  g.strokeStyle = cor; g.beginPath(); g.arc(x, y, 9, -Math.PI / 2, -Math.PI / 2 + 6.283 * clamp(k, 0, 1)); g.stroke();
  if (partes) { g.strokeStyle = HC.trilho; g.lineWidth = 1.5; for (let i = 0; i < partes; i++) { const a = -Math.PI / 2 + 6.283 * i / partes; g.beginPath(); g.moveTo(x + Math.cos(a) * 7.5, y + Math.sin(a) * 7.5); g.lineTo(x + Math.cos(a) * 10.5, y + Math.sin(a) * 10.5); g.stroke(); } }
  icone(x, y);
}
const px = (lin, pal) => (x, y) => lin.forEach((l, j) => [...l].forEach((ch, i) => { if (pal[ch]) { g.fillStyle = pal[ch]; g.fillRect(x + i * 2, y + j * 2, 2, 2); } }));
const IC = {
  vida: px(['.##.##.', '#######', '#######', '.#####.', '..###..', '...#...'], { '#': '#c8402e' }),
  sede: px(['..#..', '..#..', '.###.', '#####', '##o##', '.###.'], { '#': '#3c8cb0', o: '#bfe6f0' }),
  fome: px(['.###.', '#ooo#', '#ooo#', '#ooo#', '.###.', '..#..'], { '#': '#8a5e2e', o: '#e6bc76' }),
  sono: px(['..##.', '.#...', '#....', '#....', '.#...', '..##.'], { '#': '#d8d0f0' }),
  folego: px(['.#.#.', '#.#.#', '.....', '.#.#.', '#.#.#'], { '#': '#e8d070' }),
  sol: px(['#.#.#', '.###.', '##o##', '.###.', '#.#.#'], { '#': '#f0b040', o: '#fff0b0' }),
  frio: px(['#.#.#', '.#o#.', '##o##', '.#o#.', '#.#.#'], { '#': '#a8d8f0', o: '#ffffff' }),
};
const noMeio = (f, w, h) => (x, y) => f(Math.round(x - w), Math.round(y - h));   // ícone de pixels centrado (w, h: metade do tamanho)
const icImg = (img, t = 14) => (x, y) => g.drawImage(img, Math.round(x - t / 2), Math.round(y - t / 2), t, t);
// o rostinho de cada um para a barra dele no canto (recortado do desenho, uma vez só)
const ICJ = {};
function iconeJoca(joca) {
  if (ICJ[joca.nosso]) return ICJ[joca.nosso];
  { const cv2 = document.createElement('canvas'); cv2.width = cv2.height = 32; if (rostoDaArte(cv2.getContext('2d'), joca, 32)) return (ICJ[joca.nosso] = cv2); }
  if (vemAi(joca)) return VAZIO;   // o desenho dele está chegando: o rostinho espera
  const F = FOLHA[joca.folha], qd0 = quadroComRoupa(joca.folha, joca.roupa, F.col.parado, 0), a = EXTRAS_INFO.ancoras.baixo.parado.cab;
  const cv2 = document.createElement('canvas'); cv2.width = cv2.height = 16;
  const c = cv2.getContext('2d'); c.imageSmoothingEnabled = false;
  c.drawImage(qd0.img, qd0.x + F.ox + Math.round(a[0]) - 16, qd0.y + F.oy + Math.round(a[1]) - 14, 32, 32, 0, 0, 16, 16);
  return cv2;
}
function hud() {
  const s = Math.max(1, Math.round(2 / TELA.esc));
  g.save(); g.scale(s, s); desenhaNumeros(s);
  const n = eu.need, luta = bandidos.some(b => b.ia === 'luta' && !b.caido) || ferasBravas().some(f => f.ia === 'luta');
  // o rastro claro da vida: desce devagar até a vida de verdade
  const agora = G.t, dtH = Math.min(0.1, agora - (G.hudT || agora)); G.hudT = agora;
  G.hudV = eu.vida >= (G.hudV ?? 1) ? eu.vida : Math.max(eu.vida, G.hudV - dtH * (G.hudVesp > 0 ? 0 : 0.45));
  if (eu.vida < (G.hudVv ?? 1) - 0.002) G.hudVesp = 0.5; G.hudVesp = (G.hudVesp || 0) - dtH; G.hudVv = eu.vida;
  let y = 12;
  // vida e fôlego: o medalhão do coração e as duas barras
  if (eu.vida < 0.97 || eu.sangra > 0.02 || eu.fol < 0.98 || luta || G.hudV > eu.vida + 0.01) {
    const pisca = eu.sangra > 0.02 && Math.floor(G.t * 3) % 2;
    barra(30, y, 160, 13, eu.vida, pisca ? '#ff6a4a' : eu.vida < 0.25 ? '#e04a30' : '#c8402e', G.hudV);
    barra(30, y + 15, 118, 8, eu.fol, eu.cansado ? '#a86a3a' : '#7ab84a');
    medalha(21, y + 11, 13); noMeio(IC.vida, 7, 6)(21, y + 11);
    y += 36;
  }
  // fome, sede, sono e cantil: mostradores redondos, só os que importam agora
  let x = 21;
  const dials = [];
  const maq = raca().maquina;   // v49: no Casco a fome é óleo e a sede é calor
  if (n.fome > 0.35) dials.push([1 - n.fome, n.fome > 0.75 && Math.floor(G.t * 4) % 2 ? '#e05a3a' : maq ? '#8a7a5a' : '#d8a04e', maq ? icImg(ICONE.oleo, 14) : noMeio(IC.fome, 5, 6)]);
  if (n.sede > 0.35) dials.push([1 - n.sede, n.sede > 0.75 && Math.floor(G.t * 4) % 2 ? '#e05a3a' : maq ? '#f08040' : '#4aa0c8', maq ? noMeio(IC.sol, 5, 5) : noMeio(IC.sede, 5, 6)]);
  if (n.sono > 0.35) dials.push([1 - n.sono, '#9a90cc', noMeio(IC.sono, 5, 6)]);
  const corpo = eu.corpo;
  if (aguaMax(corpo)) dials.push([Math.min(1, corpo.agua / aguaMax(corpo)), '#4aa0c8', icImg(ICONE.cantil, 14), 4]);
  if (armaDe(eu).classe === 'arco') { const id = armaDe(eu).tiro ? armaDe(eu).municao : UTI.flecha(); if (id) dials.push([Math.min(conta(corpo.grade, id), ITENS[id].max) / ITENS[id].max, id === 'flechaFogo' ? '#f08a2a' : id === 'flechaFerro' ? '#9ab0c0' : '#c8a46a', icImg(ICONE[id], 14)]); }
  if (corpo.lampiaoAceso && tem(corpo, 'lampiao')) dials.push([1, '#ffd25a', icImg(ICONE.lampiao, 14)]);
  const CL = G.clima;
  if (CL && (G.queima > 0.15 || CL.sol > 0.6)) dials.push([1 - G.queima, G.queima > 0.5 && Math.floor(G.t * 4) % 2 ? '#e05a3a' : '#f0a040', noMeio(IC.sol, 5, 5)]);
  if (CL && CL.frio > 0.25) dials.push([1 - CL.frio, CL.frio > 0.6 && Math.floor(G.t * 4) % 2 ? '#e8f4ff' : '#8cc4e8', noMeio(IC.frio, 5, 5)]);
  if (dials.length) { for (const [k, c, ic, pt] of dials) { mostrador(x, y + 11, k, c, ic, pt || 0); x += 27; } y += 28; }
  // os companheiros: rostinho e uma barra fina para cada um
  for (const joca of soltos()) {
  const falta = [['fome', '#d8a04e', 5, 6], ['sede', '#4aa0c8', 5, 6], ['sono', '#9a90cc', 5, 6]].filter(([k]) => joca.need[k] > (k === 'sono' ? 0.8 : 0.65));   // só quando aperta
  if (joca.vida < 0.97 || luta || joca.caido || falta.length) {
    barra(30, y + 5, 80, 8, joca.caido ? 0.02 : joca.vida, joca.caido && Math.floor(G.t * 2) % 2 ? '#6a5a4a' : '#c87a3a');
    medalha(21, y + 9, 9); g.save(); g.beginPath(); g.arc(21, y + 9, 7, 0, 6.283); g.clip(); g.drawImage(iconeJoca(joca), 13, y + 1, 16, 16); g.restore();
    taticaHud(joca, y); { let fx = luta && joca.tatica && joca.tatica !== 'junto' ? 200 : 126; for (const [k, cor, w, h] of falta) { mostrador(fx, y + 9, 1 - joca.need[k], joca.need[k] > 0.85 && Math.floor(G.t * 4) % 2 ? '#e05a3a' : cor, noMeio(IC[k], w, h)); fx += 26; } } y += 24;
  } }
  const mc = merc();
  if (mc && (mc.vida < 0.97 || luta || mc.caido)) {
    barra(30, y + 5, 80, 8, mc.caido ? 0.02 : mc.vida, mc.caido && Math.floor(G.t * 2) % 2 ? '#6a5a4a' : '#8aa0b8');
    medalha(21, y + 9, 9); g.font = '700 11px "Alegreya Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillStyle = '#f4e4c0'; g.fillText(mc.nome[0], 21, y + 10); g.textBaseline = 'alphabetic';
    taticaHud(mc, y); y += 24;
  }
  // cunhas: o símbolo e o valor
  if (corpo.cunhas) {
    medalha(21, y + 9, 9); g.drawImage(ICONE.cunha, 13, y + 1, 16, 16);
    g.font = '700 15px "Alegreya Sans", sans-serif'; g.textAlign = 'left'; g.textBaseline = 'middle';
    g.fillStyle = HC.borda; g.fillText(String(corpo.cunhas), 36, y + 10); g.fillStyle = '#f4d48a'; g.fillText(String(corpo.cunhas), 35, y + 9);
    g.textBaseline = 'alphabetic';
  }
  // sol ou lua num arco: mostra a hora sem número
  const W = VW / s, cx = W - 40, cy = 34, h = hora(), dia = h >= 6 && h < 18;
  const k = dia ? (h - 6) / 12 : ((h + 6) % 24) / 12, a = Math.PI * (1 - k);
  g.strokeStyle = 'rgba(255,240,200,.35)'; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, 24, Math.PI, 0); g.stroke();
  const sx = cx + Math.cos(a) * 24, sy = cy - Math.sin(a) * 24;
  if (dia) { g.fillStyle = '#ffd860'; g.beginPath(); g.arc(sx, sy, 6, 0, 6.283); g.fill(); }
  if (!dia) desenhaLuas(cx, cy, sx, sy);
  if (G.notaT > 0) caderninho(s);
  if (OPC.minimapa !== false && !(G.fala && innerWidth < 1600)) { minimapa(s); if (G.torm > 0.05 && !eu.sub) poeiraNoMini(s); }
  g.restore();
}
// v58: anotou no diário: um caderninho aparece um instante ao lado do minimapa
function caderninho(s) {
  const k = Math.min(1, G.notaT * 2, (2.8 - G.notaT) * 4), x = OPC.minimapa !== false ? 126 : 16, y = Math.round(VH / s - 34 - 4 * k);
  g.globalAlpha = clamp(k, 0, 1);
  g.fillStyle = HC.borda; g.fillRect(x - 1, y - 1, 22, 20); g.fillStyle = '#6a3a22'; g.fillRect(x, y, 20, 18); g.fillStyle = '#ecdcb4'; g.fillRect(x + 2, y + 1, 16, 15); g.fillStyle = '#b89a6a'; g.fillRect(x + 9, y + 1, 1, 15);
  g.fillStyle = '#5a4632'; const n = clamp((2.8 - G.notaT) * 9, 0, 15); for (let i = 0; i < n; i++) g.fillRect(x + (i < 8 ? 3 : 11) + (i % 3) * 2, y + 3 + (i % 8 >> 1) * 3, 2, 1);
  g.globalAlpha = 1;
}
// ---------- o minimapa redondo, no canto de baixo à esquerda ----------
// Pintado num quadro à parte quatro vezes por segundo (o mapa de papel, o que ainda não foi visto coberto, os lugares)
const NO_MINI = new Set(['flecha', 'flechaFerro', 'facaArr', 'dardo', 'boleadeira']);
const MINI = { c: null, t: -1, R: 52, VIS: 3600 };
function poeiraNoMini(s) {   // na tempestade o minimapa some na poeira
  const R = MINI.R, H = VH / s, ox = 14 + R, oy = H - 14 - R;
  g.save(); g.beginPath(); g.arc(ox, oy, R - 2, 0, 6.283); g.clip();
  g.globalAlpha = Math.min(0.92, G.torm * 1.1); g.fillStyle = '#b88c58'; g.fillRect(ox - R, oy - R, 2 * R, 2 * R);
  g.globalAlpha = 0.5 * G.torm; g.fillStyle = '#e8c896';
  for (let i = 0; i < 14; i++) { const y = oy - R + ((i * 37 + G.t * 60) % (2 * R)), x = ox - R + ((i * 53 + G.t * 140) % (2 * R)); g.fillRect(x, y, 18, 1); }
  g.restore(); g.globalAlpha = 1;
}
function minimapa(s) {
  const EU = ondeNoMapa(), subMapa = eu.sub && !casaEm(eu.x, eu.y), F = folhaDoMapa(M, G, subMapa);
  const R = MINI.R, D = R * 2, H = VH / s, ox = 14 + R, oy = H - 14 - R;
  if (!MINI.c) { MINI.c = document.createElement('canvas'); MINI.c.width = MINI.c.height = D * 2; }
  if (G.t - MINI.t > 0.25 || G.t < MINI.t) {
    MINI.t = G.t;
    const c = MINI.c, mg = c.getContext('2d', { willReadFrequently: true }), W2 = c.width, k = W2 / MINI.VIS, x0 = EU.x - MINI.VIS / 2, y0 = EU.y - MINI.VIS / 2;
    const kx = F.img.width / F.w, ky = F.img.height / F.h;
    mg.imageSmoothingEnabled = true; mg.fillStyle = '#cdb88c'; mg.fillRect(0, 0, W2, W2);
    mg.drawImage(F.img, (x0 - F.x0) * kx, (y0 - F.y0) * ky, MINI.VIS * kx, MINI.VIS * ky, 0, 0, W2, W2);
    mg.fillStyle = 'rgba(250,236,200,.42)'; mg.fillRect(0, 0, W2, W2);   // o papel do visto, mais claro
    mg.fillStyle = '#7a5e3e';   // o que ainda não foi visto: papel escuro
    const i0 = Math.max(0, Math.floor((x0 - F.x0) / CEL)), i1 = Math.min(F.gw - 1, Math.floor((x0 - F.x0 + MINI.VIS) / CEL)), j0 = Math.max(0, Math.floor((y0 - F.y0) / CEL)), j1 = Math.min(F.gh - 1, Math.floor((y0 - F.y0 + MINI.VIS) / CEL));
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) if (!F.visto[j * F.gw + i]) mg.fillRect(Math.floor((i * CEL + F.x0 - x0) * k), Math.floor((j * CEL + F.y0 - y0) * k), Math.ceil(CEL * k) + 1, Math.ceil(CEL * k) + 1);
    const viu = (x, y) => x >= F.x0 && y >= F.y0 && x < F.x0 + F.w && y < F.y0 + F.h && F.visto[Math.floor((y - F.y0) / CEL) * F.gw + Math.floor((x - F.x0) / CEL)];
    mg.fillStyle = '#3a2614';   // as construções e os montes já vistos, em manchas escuras
    for (const c of M.coisas) {
      if (c.tipo !== 'peca' || c.oculto || !(c.raio > 24) || Math.abs(c.x - EU.x) > MINI.VIS / 2 + 200 || Math.abs(c.y - EU.y) > MINI.VIS / 2 + 200 || !viu(c.x, c.y)) continue;
      const r = Math.max(3.5, c.raio * k * 0.9);
      if (c.caixas) for (const [bx, by, bw, bh] of c.caixas) mg.fillRect((c.x + bx - x0) * k, (c.y + by - y0) * k, Math.max(4, bw * k), Math.max(4, bh * k * 1.6));
      else { mg.beginPath(); mg.ellipse((c.x - x0) * k, (c.y - y0) * k, r, r * 0.7, 0, 0, 6.283); mg.fill(); }
    }
    for (const l of Object.values(LUGAR)) {
      if (!viu(l.x, l.y)) continue;
      const lx = (l.x - x0) * k, ly = (l.y - y0) * k; if (lx < -10 || ly < -10 || lx > W2 + 10 || ly > W2 + 10) continue;
      mg.fillStyle = '#2a1a0e'; mg.fillRect(lx - 6, ly - 6, 12, 12); mg.fillStyle = '#c8402e'; mg.fillRect(lx - 4, ly - 4, 8, 8);
    }
    const ponto = (o, cor, r) => { const px = (o.x - x0) * k, py = (o.y - y0) * k; mg.fillStyle = '#2a1a0e'; mg.beginPath(); mg.arc(px, py, r + 1.5, 0, 6.283); mg.fill(); mg.fillStyle = cor; mg.beginPath(); mg.arc(px, py, r, 0, 6.283); mg.fill(); };
    for (const b of [...bandidos, ...ferasBravas()]) if (!b.caido && b.ia === 'luta' && Math.abs(b.x - EU.x) < MINI.VIS / 2 && Math.abs(b.y - EU.y) < MINI.VIS / 2) ponto(b, '#d8402a', 3.5);
    // quem anda com você e ficou para trás: fora do círculo, o ponto encosta na borda
    const pontoB = (o, cor, r) => { const dx = (o.x - EU.x) * k, dy = (o.y - EU.y) * k, t = Math.min(1, (W2 / 2 - 10) / (Math.hypot(dx, dy) || 1)); if (t < 1 && (o.modo !== 'segue' || !!o.sub !== !!eu.sub)) return; ponto({ x: EU.x + dx * t / k, y: EU.y + dy * t / k }, cor, t < 1 ? r - 1.5 : r); };
    for (const j of soltos()) pontoB(j, '#e08a3a', 4.5);
    if (CAO.dono) ponto(CAO, '#e8c080', 3.5);
    for (const f of CARGAS) if (f.dono) ponto(f, '#9ab86a', 4);   // v50: a Corcunda e a Garapa
    if (VIAGEM.acampa && escuridao() > 0.4 && Math.abs(VIAGEM.acampa.x - EU.x) < MINI.VIS / 2 && Math.abs(VIAGEM.acampa.y - EU.y) < MINI.VIS / 2) ponto(VIAGEM.acampa, '#ffb040', 3);   // a fogueira de quem acampou
    { const m = merc(); if (m) pontoB(m, '#e0c040', 4); }
    for (const c of G.noChao) if (NO_MINI.has(c.id) && dist(c, eu) < 2400) {   // a flecha que voou para longe: um risquinho; fora do círculo, encosta na borda
      const dx = (c.x - EU.x) * k, dy = (c.y - EU.y) * k, dm = Math.hypot(dx, dy), t = Math.min(1, (W2 / 2 - 10) / (dm || 1)), px = W2 / 2 + dx * t, py = W2 / 2 + dy * t;
      mg.lineCap = 'round'; for (const [cor, l] of [['#2a1a0e', 5.5], ['#f4e6b8', 2.5]]) { mg.strokeStyle = cor; mg.lineWidth = l; mg.beginPath(); mg.moveTo(px - 4, py + 4); mg.lineTo(px + 4, py - 4); mg.stroke(); }
    }
  }
  // moldura: anel de madeira, o mapa recortado em círculo e a seta do jogador no meio
  roda(ox, oy, R + 4, HC.borda); roda(ox, oy, R + 3, HC.madeira); roda(ox, oy - 0.5, R + 2, HC.luz); roda(ox, oy, R + 2, HC.madeira); roda(ox, oy, R + 0.5, HC.borda);
  g.save(); g.beginPath(); g.arc(ox, oy, R, 0, 6.283); g.clip();
  g.imageSmoothingEnabled = true; g.drawImage(MINI.c, ox - R, oy - R, D, D); g.imageSmoothingEnabled = false;
  const sombra = g.createRadialGradient(ox, oy, R * 0.6, ox, oy, R); sombra.addColorStop(0, 'rgba(0,0,0,0)'); sombra.addColorStop(1, 'rgba(40,20,8,.3)');
  g.fillStyle = sombra; g.fillRect(ox - R, oy - R, D, D);
  if (escuridao() > 0.1) { g.fillStyle = `rgba(10,12,30,${0.45 * escuridao()})`; g.fillRect(ox - R, oy - R, D, D); }
  g.restore();
  // a seta: aponta para onde você olha
  const fx = Math.sin(eu.ang), fy = Math.cos(eu.ang) / 1.6, fl = Math.hypot(fx, fy) || 1, ax = fx / fl, ay = fy / fl;
  g.fillStyle = HC.borda; g.beginPath(); g.moveTo(ox + ax * 8, oy + ay * 8); g.lineTo(ox - ax * 5 - ay * 6, oy - ay * 5 + ax * 6); g.lineTo(ox - ax * 2, oy - ay * 2); g.lineTo(ox - ax * 5 + ay * 6, oy - ay * 5 - ax * 6); g.closePath(); g.fill();
  g.fillStyle = '#c8402e'; g.beginPath(); g.moveTo(ox + ax * 6, oy + ay * 6); g.lineTo(ox - ax * 4 - ay * 4.5, oy - ay * 4 + ax * 4.5); g.lineTo(ox - ax * 1.5, oy - ay * 1.5); g.lineTo(ox - ax * 4 + ay * 4.5, oy - ay * 4 - ax * 4.5); g.closePath(); g.fill();
  // o nome do lugar onde você está, numa plaquinha embaixo do anel
  let perto = null, pd = 1100;
  for (const l of Object.values(LUGAR)) { const d = Math.hypot(l.x - EU.x, l.y - EU.y); if (d < pd && F.visto[Math.floor((l.y - F.y0) / CEL) * F.gw + Math.floor((l.x - F.x0) / CEL)]) { pd = d; perto = l; } }
  if (perto) {
    g.font = '600 10px "Cinzel", serif'; const tw = Math.ceil(g.measureText(perto.nome).width) + 12;
    const nx = Math.max(ox, Math.ceil(tw / 2) + 3);   // nome comprido não sai pela borda
    moldura(Math.round(nx - tw / 2), oy + R - 4, tw, 14);
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#f0e0b8'; g.fillText(perto.nome, nx, oy + R + 3.5); g.textBaseline = 'alphabetic'; g.textAlign = 'left';
  }
  // o norte, numa plaquinha em cima do anel
  medalha(ox, oy - R - 2, 7);
  g.font = '700 10px "Cinzel", serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#f4d48a'; g.fillText('N', ox, oy - R - 1.5); g.textBaseline = 'alphabetic'; g.textAlign = 'left';
}

// o chão que pode aparecer logo: em volta de você e, perto de uma porta, o outro lado dela
function chaoQueVem() {
  const l = [[cam.x + VW / 2 + eu.vx * 1.5, cam.y + VH / 2 + eu.vy * 1.5, VW > 2000 ? 3 : 2]], r = VW > 1000 ? 2 : 1;
  for (const o of COB.outroLado()) l.push([...o, r]);
  if (eu.sub) { const C = casaEm(eu.x, eu.y); if (C) { if (C.porta && !(C.mina > 1)) l.push([C.porta.x, C.porta.y, r]); if (C.mina) for (const o of NOR.outroLado()) l.push([...o, r]); } else if (Math.hypot(eu.x - TUNEL.chega.x, eu.y - TUNEL.chega.y) < 1200) l.push([TUNEL.boca.x, TUNEL.boca.y, r]); return l; }
  let m = null, md = 900;
  for (const C of CASAS) if (C.porta) { const d = Math.hypot(C.porta.x - eu.x, C.porta.y - eu.y); if (d < md) { md = d; m = C.entra ? [...C.entra, r] : [C.sala[0] + C.sala[2] / 2, C.sala[1] + C.sala[3] - 30, r]; } }
  if (Math.hypot(TUNEL.boca.x - eu.x, TUNEL.boca.y - eu.y) < md) m = [TUNEL.chega.x, TUNEL.chega.y, r];
  if (m) l.push(m); return l;
}
// ---------- laço com passo fixo de 1/60 s ----------
const ERROS = new Set();
let antes = 0, sobra = 0, quadros = 0, tFps = 0;
const TRAVA = [];   // o quadro mais demorado de cada segundo, dos últimos cinco: a pior travada que o F3 mostra
document.addEventListener('visibilitychange', () => { antes = 0; });   // voltar de outra aba não é travada
// 01/01/2027: em tela rápida (144 quadros por segundo) o mundo continua andando em 60 passos, e uns quadros repetiam o de antes: o movimento
// saía aos tranquinhos. Agora o desenho fica no meio do caminho entre um passo e o outro; as contas do jogo não mudam
const SUAVE = { l: [], med: 1 / 60, desenhou: null };
function marcaPasso() {
  const l = SUAVE.l; l.length = 0; const poe = o => l.push(o, o.x, o.y); poe(cam); poe(eu);
  const cx = cam.x + VW / 2, cy = cam.y + VH / 2;
  for (const p of gente) if (p !== eu && !p.oculto && Math.abs(p.x - cx) < VW && Math.abs(p.y - cy) < VH) poe(p);
  for (const f of G.flechas || []) poe(f);
}
function desenhaNoMeio() {
  const k = Math.min(1, sobra * 60), l = SUAVE.l, volta = [];
  if (SUAVE.med > 0.0125 || G.modo !== 'jogo' || !l.length || window.__mvp.pausaTeste) { desenha(); SUAVE.desenhou = null; return; }
  for (let i = 0; i < l.length; i += 3) { const o = l[i], x = o.x, y = o.y, dx = x - l[i + 1], dy = y - l[i + 2]; if (!dx && !dy || Math.abs(dx) > 40 || Math.abs(dy) > 40) continue;   // pulo de lugar (porta, carona): sem meio do caminho
    o.x = l[i + 1] + dx * k; o.y = l[i + 2] + dy * k; volta.push(o, x, y, o.x, o.y); }
  SUAVE.desenhou = [eu.x, eu.y];
  try { desenha(); } finally { for (let i = 0; i < volta.length; i += 5) { const o = volta[i]; if (o.x === volta[i + 3]) o.x = volta[i + 1]; if (o.y === volta[i + 4]) o.y = volta[i + 2]; } }
}
function laco(agora) {
  if (antes) { const s = Math.floor(agora / 1000), u = TRAVA[TRAVA.length - 1], d = agora - antes; if (u && u[0] === s) u[1] = Math.max(u[1], d); else TRAVA.push([s, d]); while (TRAVA[0][0] < s - 4) TRAVA.shift(); }
  // 01/01/2027: a tela de 60 quadros não chega exata no relógio (16,5; 16,9...). Sem acertar, uns quadros andavam zero passos e o seguinte dois: um tremidinho
  let dt = antes ? Math.min(0.07, (agora - antes) / 1000) : 0; antes = agora; { const n = Math.round(dt * 60); if (n && Math.abs(dt - n / 60) < 0.002) dt = n / 60; }
  SUAVE.med += (Math.min(0.03, dt) - SUAVE.med) * 0.03;   // o ritmo desta tela
  sobra += G.lento > 0 ? dt * 0.3 : dt; G.lento = Math.max(0, G.lento - dt); G.flash = Math.max(0, G.flash - dt);
  if (FORA && G.modo === 'jogo') sobra = 0;
  if (window.__mvp.pausaTeste) sobra = 0;   // só nos testes: congela o mundo para a foto
  try {
    if (ESPERA && espera()) { sobra = 0; limpa(); }
    if (COBRE) { if (performance.now() < COBRE && !todosProntos()) sobra = 0; else { COBRE = 0; if (!ESPERA) $('escuro').classList.remove('on'); } }
    while (sobra >= 1 / 60 - 1e-6) { sobra -= 1 / 60; if (SUAVE.med <= 0.0125) marcaPasso(); passo(1 / 60); limpa(); }
    M.chao.calmo = !!(ESPERA || COBRE);
    desenhaNoMeio();
    M.chao.segue(chaoQueVem());   // pede o chão que vem pela frente
  } catch (erro) {   // um erro num quadro não congela o jogo: fica no console (os testes acusam) e o próximo quadro segue
    const txt = String(erro && erro.stack || erro); sobra = 0;
    if (!ERROS.has(txt)) { ERROS.add(txt); console.error('quadro com erro:', txt); }
  }
  quadros++; tFps += dt;
  if (tFps >= 0.5) { $('fps').textContent = Math.round(quadros / tFps) + ' fps · pior travada em 5 s: ' + Math.round(Math.max(0, ...TRAVA.map(t => t[1]))) + ' ms'; quadros = 0; tFps = 0; }
  requestAnimationFrame(laco);
}
// 02/01/2027: o jogo se explica (saber.js) e gente fazendo o que você também pode fazer (cenas.js)
const CEN = criaCenas({ G, eu, dist, R, som, balao, abreFala, anda, dirDe, hora, naTela: o => !eu.sub && naTela(o), pessoa: ([id]) => cidadao(id), guarda: () => LEVA_PRESO[0], preso: () => LEVA_PRESO[1], briga: () => bandidos.some(b => !b.caido && !b.oculto && b.ia === 'luta' && dist(b, eu) < 900),
  lasca: (x, y) => faisca(x, y, '#d8c8a0', 5), mantem: t => CAV.mantem(t), folhaGesto: p => { const u = p.nosDe && HEROI.cava(p.nosDe); return u && (p.gesto !== 'pica' || !!folhaNova('picareta_cava')); } });
const SAB = criaSaber({ visto: q => !!G.visto && !!LUGAR[q] && vistoEm(LUGAR[q].x, LUGAR[q].y),  G, eu, som, $, balao, conta: id => conta(eu.corpo.grade, id), ligada: () => OPC.ajuda,
  obras: () => Object.values(BAS.PECAS), encaixa: id => ENCAIXES[id] && ENCAIXES[id].diz,
  banhos: id => Object.entries(BANHOS).filter(([, b]) => id in b.pede).map(([k, b]) => (b.quem.length > 1 ? 'O Ferreiro Bento e o Mestre Tenaz põem' : b.quem[0] === 'bento' ? 'O Ferreiro Bento põe' : 'O Mestre Tenaz, na Forja dos Trilhos, põe') + ' isto numa arma: ' + EFEITOS[k].nome.toLowerCase() + '.'),
  ocupado: () => G.modo !== 'jogo' || !!(G.fala || G.menu || G.evento || G.monta || PN.aberto || BAS.aberto() || SAB.aberto() || CRI.aberto()) || DES.preso(),
  junto: () => soltos().find(j => !j.caido && !!j.sub === !!eu.sub && j.modo !== 'espera' && dist(j, eu) < 500) || null,
  mapaNovo: () => eu.corpo.grade.l.some(e => /^(mapa|carta)/.test(e.it.id)),
  estado: () => { const perto = (o, d) => !o.caido && !o.oculto && !!o.sub === !!eu.sub && o.ia === 'luta' && dist(o, eu) < d, luta = bandidos.some(b => perto(b, 620)) || ferasBravas().some(f => perto(f, 620)), a = eu.corpo.eq.arma1;
    return { luta, perigo: luta, novo: G.dia <= 3, sangra: raca().maquina ? 0 : eu.sangra, noite: escuridao() > 0.6, peso: pesoTotal(eu.corpo) / Math.max(1, cargaMax(eu.corpo)), pior: Math.max(eu.ferida.pernas || 0, eu.ferida.braco || 0), grave: Object.keys(G.dest.grave).length > 0, dentro: !!eu.sub,
      caido: bandidos.some(b => (b.caido || b.apagado) && !b.oculto && !b.cativo && !b.morreuT && !!b.sub === !!eu.sub && dist(b, eu) < 130), cega: !!a && (a.gasto || 0) >= 0.75, fogo: M.fogos.some(f => dist(f, eu) < 420) }; } });
const FIM = criaFim({ G, eu, bichos: () => Object.values(G.solo && G.solo.b || {}).filter(b => b.morto).length, pecas: () => (G.base && G.base.b && G.base.b.pecas || []).filter(p => !p.obra).length, grupo: k => FACCAO[k].nome, juntos: () => soltos().map(j => j.nome).concat(merc() ? [merc().nome] : []), cao: () => CAO.dono, falta: () => ['perna', 'braco'].filter(p => G.memb.eu && G.memb.eu[p]).map(p => p === 'perna' ? 'uma perna' : 'um braço').join(' e '), foto: () => meuRetrato(true) });
const FOG = criaFogos({ membros: () => MEMB.receitas(), flechaFogo: () => { const gr = eu.corpo.grade; tira(gr, 'flecha', 5); tira(gr, 'trapos', 1); tira(gr, 'oleo', 1); const sobra = guarda(gr, 'flechaFogo', 5); if (sobra) largaChao('flechaFogo', sobra); som.enfaixa(); aviso('Cinco pontas com trapo e óleo. Pegam fogo quando saem da corda.', 2.6); }, G, eu, M, dist, som, aviso, escolhas, conta, tem, LUGAR, temCru, barra: (x, y) => M.terras.barra(x, y), gente: () => cidadaos, lojistas: () => cidadaos.filter(c => c.loja && !c.sub && !c.oculto),
  peca: (x, y) => { const p = cen.pecas.fogueira; return { tipo: 'peca', nome: 'fogueira', x, y, img: IMG.fogueira, ox: p.pe[0], oy: p.pe[1], raio: p.raio }; },
  deViagem: () => [VIAGEM.acampa, ...EST.fogos()].filter(Boolean), obras: () => (G.base && G.base.b ? G.base.b.pecas : []),
  assa: c => { if (temCru()) { eu.estado = 'assa'; eu.acao = { c, t: 0, dur: 2.4 }; eu.vx = eu.vy = 0; } }, ensopado: () => (HAB.temEnsopado() ? HAB.ensopado : null), podeSentar: f => PRO.podeSentar(f), senta: f => PRO.senta(f),
  lenha: f => { tira(eu.corpo.grade, 'lenha', 1); f.fim = Math.min(agoraMin() + 16 * 60, f.fim + 5 * 60); som.achou(); aviso('A lenha pega. A fogueira vai durar mais.', 2); },
  monta: () => comecaMontar(), arma: () => { const e = eu.corpo.grade.l.find(o => o.it.id === 'tendaLevar'); if (e) usaItem(e); }, martelo: () => BAS.martelo(), podeBase: () => BAS.pode(), base: () => BAS.abre(), guia: () => BAS.comoConstruir(false) });
FOG.semeia();
novoJogo();
telaInicio();
requestAnimationFrame(laco);
// v68: as falas do segredo e os boatos em par (segredo.js), no fim da lista de cada um
for (const [k, l] of Object.entries(FALAS)) PROSA[k].push(l);
{ const n = BOATOS.length / 4; PARES.forEach((l, i) => BOATOS.splice(Math.round(n * (i + 1)) + i, 0, () => l)); }   // as duas versões nunca saem juntas
window.__mvp = { lePad, E, FIM, encerra, carregaEspaco, SAB, CEN, completa, TEM, CAN, recebe, aplicaEfeito, MEMB, MECANICOS, SUAVE, mapaDeCores, AP, CRI, PES, RET, BARBEIROS, criaPersonagem, meuRetrato, corpoEu, ESC, RESP, BOL, MRC, textoDica, SOLO, FAC, LUGAR_TOMA: { acampamento: LUGAR.acampamento, encruzilhada: ENCRUZILHADA, tuneis: TUNEL.boca, raspagem: LUGAR.raspagem }, COMC, EST, largaChao, SALAS_E_CASAS, viraAlvo, miraveis, naVista, VID, FOG, PARADAS, BIO, VPE, COB, corDoCeu, cargaDe, FERAS, CASAS, dispensa, naTela, abasteceLojas, falaQuadro, sombras: () => [...SIL.keys()].filter(k => k.startsWith('heroi:')).map(k => k.slice(6, 40)).filter((k, i, l) => l.findIndex(o => o.split('|')[0] === k.split('|')[0]) === i), VAZ, CART, desenhaMapaEm, CAT, RIV, eventoPasso, assalta, redesenhaPainel: () => desenhaPainel(), PRO, SEG, mundoHTML, PROSA, BOATOS, PAGINAS, abreAchado, falaJoca, abreJaulas, postosDe, prosa, falaZuleica, boatoBom, leMapa, passoLutador, mundoAnda, VIT, vista: () => [VW, VH], fechaPainel, abreLoja, joca_diz, MANHAS: { DEFENDE, ROLA, RITMO, REVIDA, AFOITO }, assobia, comEscamado, comGuarda, FER, JOC, HEROI, ARTE, arrumaJoca, quadroDe, CAV, COM, usa, comecaViagem, fimDaViagem, empurra: p => empurra(p, M.coisas, []), CAR, limpaToques: () => limpa(), joca, joca2, NOSSOS, HAB, bancada, barulho, comecaRola, UTI, NIT, DUN, NOR, DES, novoJogo, jogaFora, DIN, IMS, estadoSom, vozDe, passantes, luzes, naCadeira, gesto, zuleica, celeste, precoVendaIt, extenso: n => extenso(n), repoeAchados, pausaTeste: false, desenha, moveBicho: move, comecaMordida, passoMordida, quadroFera, QUADROS, comecaFala: abreFala, armaNoCorpo, EST, DON, ARTE, HEROI, NITIDA, OPC, TELA, boato, amanhecer, derruba, levanta, gente, novoContrato, fechaFala, fechaMenu, mudaZoom, passo, patrulhaF, amistoso, protegido, passaTempo, falaCidadao, falaViajante, recebe, dadosSave, confia, confiado, falaFendas, falaJarro, usaNascente, paraBomba, dormePouso, usaCorda, fatorDe, noBranco, naFenda, BRANCO, abasteceLojas, LOJAS, vesteEu, desenhoDe, desenhaExtras, caraDe, falaCarga, CARGAS, CARGA, compraCarga, falaGuilda, revistaNave, consertaCasco, odete, RACAS, LUAS, brilhoLua, duasCheias, noiteBrava, luar, passoMiragem, tocas, trilhaAte, trilhasDoDia, cenaDeBriga, VIAGEM, viajantes, comecaViagem, fimDaViagem, forcaTormenta, tempestadeDoDia, abrigado, areiaMexe, semeiaAchados, abreAchado, poeAchado, lugarAberto, ACH, abreOrdens, ordensDe, daOrdem, mochilaDoJoca, arrumaJoca, TATICAS, merc, passoAmigo, pesoAlvo, armaPraTatica, deixaCarcaca, idadeC, cheira, carcacaPerto, FERA, agoraDia, assalta, passoCao, estadoCao, caoRitmo, estica, MURALHA, MW, MH, clima, trocasDaRoupa, BAR, CASAS, casaEm, ondeNoMapa, entraCasa, saiCasa, dentroTunel, aprende, comecaAbertura, ABERTURA, MIGRA: SAVE.MIGRA, FERAS, CAO, ferasBravas, voltamFeras, aplicaSave, acendeFogueira, passoFogueiras, cen, cidadaos, falaCidadao, boato, eu, G, M, bandidos, zuleica, celeste, armeiro, guardas, cam, LUGAR, SAVE, dadosSave, passaTempo, usaItem, abreLoja, abrePausa, pertoDe, escuridao,
  interativos, usa, LENDARIAS, EMB, CAN, CIN, ARC, VER, BAS, abreFala, comecaEvento, amanhecer, OPC, TELA, mudaZoom, PN, abrePainel: aba => abrePainel(ctxPainel, aba), ITENS, guarda, tem, conta, novoItem, quadroDe, comecaGolpe, sorteia, nomeIt, novaLendaria, guardaIt, EXTRA, PASSADA, PASSO_Q, MINERIO, oficina, joca, mudaFama, fama, machuca, guardas, abreLoja, renovaMural, textoContrato, CALANGOS, estadoMusica, QUADRO, TUNEL, temCasa, bancada, armasGastas, gastaFio, trocaArma, revistaCobrador, cidadao, derruba };
