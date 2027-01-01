// Gente com cara própria: folhas do Blender com o dobro dos pixels (sprite-detalhado/gente*.py), uma por personagem.
// Cada folha pesa uns 20 MB aberta, então só fica na memória a de quem está por perto; até ela chegar (ou se o quadro
// não existe nela, como um golpe de quem só conversa), quem chama desenha a folha comum da raça.
// Quem luta tem a folha repartida (sprite-detalhado/repartir.py): a de andar vem primeiro, e a de correr e as de golpe só
// quando são usadas. Assim um bandido parado ocupa 14 MB em vez de 60.
const PASTA = 'arte/gente/', V = '?v=88', MAX = 20, ESPERA = 20;   // quantas folhas guardar, e segundos sem ver antes de soltar
export const COM_ARTE = new Set(['fiscal', 'preso_sal', 'anselmo', 'bento', 'celeste', 'cobrador', 'dimas', 'iris', 'ishka', 'joana', 'kesh', 'lauro', 'lua',
  'mirela', 'odete', 'osha', 'ruco', 'rukh', 'sira', 'tesh', 'tobias', 'tonha', 'vela', 'zuleica',
  'cravo', 'soldado', 'quiteria', 'tenaz', 'nilza', 'fuligem', 'devedor', 'parafuso',   // as Cinzas (gente8.py)
  'seiva', 'cipo', 'tari', 'broto', 'remanso', 'zelador', 'serra', 'serrador_a', 'serrador_b',   // o Verde (gente10.py)
  'zaira', 'sadi', 'mirra', 'uba', 'tome', 'nur',   // o povo do pano azul, nas Dunas (gente11.py)
  'dourado', 'aurea', 'alva', 'perolino', 'jacinta', 'nobre_a', 'nobre_b', 'cota', 'marola', 'quilha', 'baixo_a', 'baixo_b', 'baixo_c',   // a Arca (gente9.py)
  'piaba', 'cumbuca', 'moema', 'canico', 'tainha', 'garca', 'pitu', 'barreiro', 'jurema', 'sangrador', 'folheiro', 'olinda', 'benedito', 'ferrao', 'zita', 'caco', 'cisca', 'dalvo', 'grauna', 'rebite', 'estopa', 'cabo', 'sarrafo', 'maresia', 'gaivota', 'lastro', 'dique', 'nina', 'craca', 'faisco', 'alvina', 'jua', 'sume', 'falso', 'eco', 'panela', 'vidro', 'surdo', 'la', 'teo', 'pedra', 'corisca',   // as cinco regiões vivas (gente14 a gente16.py)
  'firma', 'tonico', 'damiao', 'nuno', 'abilio', 'marilda', 'rosalvo', 'dita', 'gute', 'cida', 'no_cego',   // a Vila na Pedra e a cidade velha (gente13.py)
  'cobra_estrada', 'cascalho', 'jandira', 'tibo', 'irani', 'abade', 'novica', 'zinco',   // as terras novas (gente7.py)
  'sesh', 'varo', 'nila', 'oru', 'nair', 'onofre', 'ruk', 'dalva', 'jari', 'ubaldo', 'cidalia', 'quirino', 'poupado',
  'ravi', 'brita', 'pequi', 'guarda_ferrugem', 'guarda_pf', 'escolta', 'corrente_a', 'corrente_b', 'raspador', 'bandido1', 'bandido2', 'bandido3', 'dente', 'brasa', 'capataz',
  'cao_velho', 'mao_torta', 'viuva', 'ilario', 'ze_faisca', 'ticao', 'riscado', 'ferreiro', 'tecela', 'benzedeira', 'aguadeiro', 'oleiro', 'cantora', 'catador', 'anciao', 'ferido', 'fagulha', 'borralho', 'cinza', 'carvao', 'rato', 'selvagem', 'mascate', 'peregrino', 'mestre_caravana', 'carregador', 'carregadora', 'caravaneiro',
  'juvenal', 'mariana', 'bitu', 'escoltasua', 'balbino', 'nhafilo', 'zefa', 'tiaolima', 'grilo', 'setecortes', 'calado', 'bigorna', 'ilda', 'rufino', 'tamanco', 'faisca']);   // os três caminhos (gente17.py)
// Os animais novos (sprite-detalhado/bichos*.py) usam o mesmo caminho, na pasta deles. passo: quanto o pé apoiado anda por
// quadro andando e correndo (medido na pose do Blender); a Couraça e a Mãe têm três direções espelhadas para pesar menos.
import { PASSOS_NOVOS } from './feras.js?v=88';
export const BICHOS = { hiena: [4.4, 14.6], couraca: [8.9, 28.9], raposa: [3.2, 11.8], fucador: [4.4, 15.3], cao: [4.4, 15.3], corcunda: [9.3, 26.4], garapa: [5.8, 12], calango: [1.8, 3.3], bode: [6.05, 20.2], capivarao: [6, 20.9], mulaferro: [8.1, 23.7], cascolargo: [3.6, 10.5], pisaleve: [10.5, 29.3], lanudo: [5.6, 18.1], avo: [8.1, 27], nevoa: [8.4, 27.5], cinzento: [7.9, 27.5], ...PASSOS_NOVOS };
const caminho = n => (n in BICHOS ? 'arte/bichos/' : PASTA) + n;
// a imagem já aberta (descomprimida fora do jogo, em vez de na hora do primeiro desenho, que travava). src: o nome, para a sombra.
// Pelo arrayBuffer, e não por r.blob(): esse fica guardado no navegador e a memória sobe a cada folha
export async function abreImagem(src) { const r = await fetch(src); if (!r.ok) throw new Error(src); const b = await createImageBitmap(new Blob([await r.arrayBuffer()], { type: 'image/png' })); b.src = new URL(src, location.href).href; return b; }
// devolve a memória da imagem que ninguém mais usa (sem isto o navegador só devolve quando quer). Espera um pouco: o quadro de agora ainda pode estar desenhando com ela
export const fechaImagem = img => { if (img && img.close) setTimeout(() => img.close(), 3000); };
// o corpo machucado (sprite-detalhado/ferido.py): uma folha por lugar do corpo, que só chega quando alguém perto se fere ali
export const COM_FERIDO = new Set('avo nevoa cinzento bode cida no_cego aurea bandido1 bandido2 bandido3 borralho brasa brita cabra calango cao cao_velho capataz capivara caranguejo carvao cascalho casuar cinza cobra_estrada corcunda corrente_a corrente_b corticol couraca cravo dente dorminhoco dourado enterradeira escolta fagulha fucador garapa guarda_ferrugem guarda_pf hiena ilario mae mao_torta mastim milhafre nadasal onca orelhapreta pequi pernalta quebraossos raposa raspador rato ravi riscado selvagem serra serrador_a serrador_b soldado ticao vigia viuva ze_faisca capivarao cascolargo corisca craca falso fiscal folheiro grauna jurema lanudo mulaferro nina pedra pisaleve rebite sangrador sume escoltasua setecortes calado bigorna ilda tamanco faisca'.split(' '));   // quem pode se ferir e já tem o desenho
const FERIDO = new Map();   // nome -> { info, partes: { grupo: { img, vista } } }
export function ferido(nome, grupo, agora) {
  if (!COM_FERIDO.has(nome)) return null;
    // a folha deste ferimento já está aqui? (null: este desenho não existe)
  let a = FERIDO.get(nome); if (!a) { a = { partes: {} }; FERIDO.set(nome, a); fetch(caminho(nome) + '_ferido.json' + V).then(r => r.json()).then(i => { a.info = i; a.col = Object.fromEntries(i.colunas.map((c, n) => [c, n])); }).catch(() => { a.falhou = true; }); }
  if (!a.info) return a.falhou ? null : false; if (!a.info.grupos.includes(grupo)) return null;
  let p = a.partes[grupo]; if (!p) { p = a.partes[grupo] = {}; abreImagem(caminho(nome) + '_' + grupo + '.png' + V).then(i => { p.img = i; }).catch(() => { p.falhou = true; }); }
  p.vista = agora; return p.falhou ? null : !!p.img;
}
export const passosDoFerido = nome => { const a = FERIDO.get(nome); return a && a.info ? a.info.passos : null; };
export const EH_FERIDO = /^(manca|braco|costela|tonto|pata|corpo)/;
const FOLHAS = new Map();   // nome -> { pronta, img, info..., vista }
export const estado = () => [...FOLHAS].map(([n, a]) => [n, !!a.pronta]);
export const falhou = n => !!(FOLHAS.get(n) || {}).falhou;
export const mega = () => { let s = 0; for (const [, a] of FOLHAS) { if (a.img) s += a.img.width * a.img.height * 4e-6; if (a.partes) for (const g in a.partes) { const p = g && a.partes[g]; if (p && p.img) s += p.img.width * p.img.height * 4e-6; } } for (const [, a] of FERIDO) for (const g in a.partes) if (a.partes[g].img) s += a.partes[g].img.width * a.partes[g].img.height * 4e-6; return s; };   // memória das folhas abertas

export function pede(nome, agora) {   // devolve a folha se já chegou; senão manda buscar
  let a = FOLHAS.get(nome);
  if (!a) {
    a = { nome, pronta: false, vista: agora }; FOLHAS.set(nome, a);
    Promise.all([fetch(caminho(nome) + '.json' + V).then(r => r.json()), abreImagem(caminho(nome) + '.png' + V)]).then(([info, img]) => {
      if (info.grupos) a.partes = Object.fromEntries([...new Set(info.grupos)].map(g => [g, g ? null : { img, vista: Infinity }]));
      Object.assign(a, { img, info, d: info.dens, ox: info.pes[0], oy: info.pes[1], linhas: info.linhas, pronta: true, col: Object.fromEntries(info.colunas.map((c, i) => [c, i])) });
    }).catch(() => { a.falhou = true; });   // sem a folha, fica o desenho comum
  }
  a.vista = agora;
  return a.pronta ? a : null;
}
// busca um pedaço da folha de quem luta ('corre', 'golpe', 'estoca', 'pancada', 'arco', 'rola'); devolve quando chegou
export function parte(nome, g, agora) {
  const a = FOLHAS.get(nome); if (!a || !a.partes || !(g in a.partes)) return null;
  let p = a.partes[g];
  if (!p) { p = a.partes[g] = { img: null }; abreImagem(caminho(nome) + '_' + g + '.png' + V).then(img => { p.img = img; }).catch(() => { p.falhou = true; }); }
  if (g) p.vista = agora;
  return p;
}
export function solta(agora) {   // esquece quem ficou para trás
  for (const [, a] of FERIDO) for (const g in a.partes) { const p = a.partes[g]; if (p.img && Math.abs(agora - p.vista) > ESPERA) { fechaImagem(p.img); delete a.partes[g]; } }
  for (const [, a] of FOLHAS) if (a.partes) for (const g in a.partes) { const p = a.partes[g]; if (p && g && (p.img || p.falhou) && Math.abs(agora - p.vista) > ESPERA) { a.partes[g] = null; fechaImagem(p.img); } }
  if (FOLHAS.size <= MAX) return;
  const velhas = [...FOLHAS].filter(([, a]) => (a.pronta || a.falhou) && Math.abs(agora - a.vista) > (FOLHAS.size > MAX * 1.8 ? 2 : FOLHAS.size > MAX * 1.5 ? 4 : ESPERA)).sort((x, y) => x[1].vista - y[1].vista);
  for (const [n, a] of velhas.slice(0, FOLHAS.size - MAX)) { FOLHAS.delete(n); fechaImagem(a.img); if (a.partes) for (const g in a.partes) if (g && a.partes[g]) fechaImagem(a.partes[g].img); }
}
// quem só anda e conversa não tem todos os quadros: correr usa o passo, e o susto usa o parado
export function quadro(a, q, linha) {
  if (EH_FERIDO.test(q)) {
    const W = FERIDO.get(a.nome), c = W && W.col ? W.col[q] : undefined, p = c === undefined ? null : W.partes[W.info.grupos[c]]; if (!p || !p.img) return quadro(a, 'parado', linha);
    const vira = W.info.espelho && linha in W.info.espelho, k = W.info.quadros[(vira ? W.info.espelho[linha] : linha) + ',' + c]; if (!k) return quadro(a, 'parado', linha);
    k.img = p.img; k.vira = !!vira; return k;
  }
  let c = a.col[q];
  if (c === undefined && q.startsWith('corre')) c = a.col['passo' + q.slice(5)];
  if (c === undefined && (q === 'dano' || q === 'bloqueio')) c = a.col.parado;
  if (c === undefined && a.nome in BICHOS) c = a.col.parado;   // bicho de carga não morde: fica parado
  const vira = a.info.espelho && linha in a.info.espelho; if (vira) linha = a.info.espelho[linha];
  let k = c === undefined ? null : a.info.quadros[linha + ',' + c] || null, img = a.img;
  if (k && a.partes && a.info.grupos[c]) {
    const p = parte(a.nome, a.info.grupos[c], performance.now() / 1000);
    if (p.falhou) return null;
    if (p.img) img = p.img; else k = a.info.quadros[linha + ',' + (a.col[q.startsWith('corre') ? 'passo' + q.slice(5) : 'parado'])];   // o golpe ainda vem: um instante no passo ou parado
  }
  if (k) { k.img = img; k.vira = !!vira; }
  return k;
}
// 01/01/2027: só a pose que aparece vai para a placa de vídeo. A folha inteira (20 a 50 MB cada) fica fora dela: numa luta eram uns 300 MB
// por quadro, mais do que o navegador guarda na placa, e ele reenviava tudo a cada quadro
const RECORTES = new Map(), NUMERO = new WeakMap(), MAX_REC = 900; let nImg = 0;
export const recortes = () => RECORTES.size;
export function recorta(img, sx, sy, w, h) {   // o pedaço, num papel só dele; null: a imagem já é pequena
  if (img.width * img.height < 1e6 || !(w > 0 && h > 0)) return null;
  let n = NUMERO.get(img); if (!n) NUMERO.set(img, n = ++nImg);
  const k = n * 268435456 + sx * 16384 + sy; let c = RECORTES.get(k);
  if (c) { RECORTES.delete(k); RECORTES.set(k, c); return c; }
  if (RECORTES.size >= MAX_REC) { const [v, velho] = RECORTES.entries().next().value; RECORTES.delete(v); c = velho; } else c = document.createElement('canvas');
  c.width = w; c.height = h; c.getContext('2d', { willReadFrequently: true }).drawImage(img, sx, sy, w, h, 0, 0, w, h);
  RECORTES.set(k, c); return c;
}
const SEM = { mao: [0, 0], cab: [0, 0], cos: [0, 0] };
export const ancora = (a, q, linha) => { if (!a.info.ancoras) return SEM; if (EH_FERIDO.test(q)) { const W = FERIDO.get(a.nome), l = W && W.info && W.info.ancoras && W.info.ancoras[a.linhas[linha]]; if (l && l[q]) return l[q]; } const l = a.info.ancoras[a.linhas[linha]]; return l[q] || l['passo' + q.slice(5)] || l.parado; };
// sobe: quanto a parte de cima do corpo (da cintura para cima) sai do lugar: -1 respirando, positivo mancando
export function desenha(g, a, k, x, y, sobe = 0) {
  if (k.vira) { g.save(); g.translate(2 * Math.round(x), 0); g.scale(-1, 1); const k2 = k.slice(0, 6); k2.img = k.img; desenha(g, a, k2, Math.round(x), y, 0); g.restore(); return; }
  let [sx, sy, w, h, dx, dy] = k, im = k.img || a.img; const rec = recorta(im, sx, sy, w, h); if (rec) { im = rec; sx = sy = 0; }
  const d = a.d, X = x + (dx - a.ox) / d, Y = y + (dy - a.oy) / d, corte = Math.min(h, Math.round(a.oy - 74 * d - dy));
  if (!sobe || corte <= 0) { g.drawImage(im, sx, sy, w, h, X, Y, w / d, h / d); return; }
  const c0 = sobe < 0 ? Math.max(0, corte + sobe * d) : corte;   // ao subir, repete uma linha para não abrir fresta
  if (h > c0) g.drawImage(im, sx, sy + c0, w, h - c0, X, Y + c0 / d, w / d, (h - c0) / d);
  g.drawImage(im, sx, sy, w, corte, X, Y + sobe, w / d, corte / d);
}
