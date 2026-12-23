// Gente com cara própria: folhas do Blender com o dobro dos pixels (sprite-detalhado/gente*.py), uma por personagem.
// Cada folha pesa uns 20 MB aberta, então só fica na memória a de quem está por perto; até ela chegar (ou se o quadro
// não existe nela, como um golpe de quem só conversa), quem chama desenha a folha comum da raça.
// Quem luta tem a folha repartida (sprite-detalhado/repartir.py): a de andar vem primeiro, e a de correr e as de golpe só
// quando são usadas. Assim um bandido parado ocupa 14 MB em vez de 60.
const PASTA = 'arte/gente/', V = '?v=61', MAX = 20, ESPERA = 20;   // quantas folhas guardar, e segundos sem ver antes de soltar
export const COM_ARTE = new Set(['anselmo', 'bento', 'celeste', 'cobrador', 'dimas', 'iris', 'ishka', 'joana', 'joca', 'kesh', 'lauro', 'lua',
  'mirela', 'odete', 'osha', 'ruco', 'rukh', 'sira', 'tesh', 'tobias', 'tonha', 'vela', 'zuleica',
  'cravo', 'soldado', 'quiteria', 'tenaz', 'nilza', 'fuligem', 'devedor', 'parafuso',   // as Cinzas (gente8.py)
  'seiva', 'cipo', 'tari', 'broto', 'remanso', 'zelador', 'serra', 'serrador_a', 'serrador_b',   // o Verde (gente10.py)
  'dourado', 'aurea', 'alva', 'perolino', 'jacinta', 'nobre_a', 'nobre_b', 'cota', 'marola', 'quilha', 'baixo_a', 'baixo_b', 'baixo_c',   // a Arca (gente9.py)
  'cobra_estrada', 'cascalho', 'jandira', 'tibo', 'irani', 'abade', 'novica', 'zinco',   // as terras novas (gente7.py)
  'sesh', 'varo', 'nila', 'oru', 'nair', 'onofre', 'ruk', 'dalva', 'jari', 'ubaldo', 'cidalia', 'quirino', 'poupado',
  'ravi', 'brita', 'pequi', 'guarda_ferrugem', 'guarda_pf', 'escolta', 'corrente_a', 'corrente_b', 'raspador', 'bandido1', 'bandido2', 'bandido3', 'dente', 'brasa', 'capataz',
  'cao_velho', 'mao_torta', 'viuva', 'ilario', 'ze_faisca', 'ticao', 'riscado', 'ferreiro', 'tecela', 'benzedeira', 'aguadeiro', 'oleiro', 'cantora', 'catador', 'anciao', 'ferido', 'fagulha', 'borralho', 'cinza', 'carvao', 'rato', 'selvagem', 'mascate', 'peregrino', 'mestre_caravana', 'carregador', 'carregadora', 'caravaneiro']);
// Os animais novos (sprite-detalhado/bichos*.py) usam o mesmo caminho, na pasta deles. passo: quanto o pé apoiado anda por
// quadro andando e correndo (medido na pose do Blender); a Couraça e a Mãe têm três direções espelhadas para pesar menos.
import { PASSOS_NOVOS } from './feras.js?v=61';
export const BICHOS = { hiena: [4.4, 14.6], couraca: [8.9, 28.9], raposa: [3.2, 11.8], fucador: [4.4, 15.3], cao: [4.4, 15.3], corcunda: [9.3, 26.4], garapa: [5.8, 12], calango: [1.8, 3.3], ...PASSOS_NOVOS };
const caminho = n => (n in BICHOS ? 'arte/bichos/' : PASTA) + n;
// a imagem já aberta (descomprimida fora do jogo, em vez de na hora do primeiro desenho, que travava). src: o nome, para a sombra
export async function abreImagem(src) { const r = await fetch(src); if (!r.ok) throw new Error(src); const b = await createImageBitmap(await r.blob()); b.src = new URL(src, location.href).href; return b; }
// devolve a memória da imagem que ninguém mais usa (sem isto o navegador só devolve quando quer). Espera um pouco: o quadro de agora ainda pode estar desenhando com ela
export const fechaImagem = img => { if (img && img.close) setTimeout(() => img.close(), 3000); };
const FOLHAS = new Map();   // nome -> { pronta, img, info..., vista }
export const estado = () => [...FOLHAS].map(([n, a]) => [n, !!a.pronta]);
export const falhou = n => !!(FOLHAS.get(n) || {}).falhou;
export const mega = () => { let s = 0; for (const [, a] of FOLHAS) { if (a.img && a.img.close) s += a.img.width * a.img.height * 4e-6; if (a.partes) for (const g in a.partes) { const p = g && a.partes[g]; if (p && p.img) s += p.img.width * p.img.height * 4e-6; } } return s; };   // memória das folhas abertas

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
  if (a.pronta && !a.img.close && !a.abrindo) { a.abrindo = true; abreImagem(a.img.src).then(b => { a.abrindo = false; troca(a, b); }).catch(() => {}); }   // voltou: abre de novo, antes de entrar na tela
  return a.pronta ? a : null;
}
function troca(a, img) { const velha = a.img; a.img = img; if (a.partes) for (const g in a.partes) if (!g || a.partes[g] && a.partes[g].img === velha) a.partes[g].img = img; fechaImagem(velha); }
// longe da vista: guarda só o arquivo, que é pequeno, e devolve a imagem aberta. Continua dando para desenhar a qualquer momento
function dobra(a) { a.dobrando = true; const i = new Image(); i.onload = () => { a.dobrando = false; if (performance.now() / 1000 - a.vista > 3) troca(a, i); }; i.onerror = () => { a.dobrando = false; }; i.src = a.img.src; }
// busca um pedaço da folha de quem luta ('corre', 'golpe', 'estoca', 'pancada', 'arco', 'rola'); devolve quando chegou
export function parte(nome, g, agora) {
  const a = FOLHAS.get(nome); if (!a || !a.partes || !(g in a.partes)) return null;
  let p = a.partes[g];
  if (!p) { p = a.partes[g] = { img: null }; abreImagem(caminho(nome) + '_' + g + '.png' + V).then(img => { p.img = img; }).catch(() => { p.falhou = true; }); }
  if (g) p.vista = agora;
  return p;
}
export function solta(agora) {   // esquece quem ficou para trás
  for (const [, a] of FOLHAS) if (a.partes) for (const g in a.partes) { const p = a.partes[g]; if (p && g && (p.img || p.falhou) && Math.abs(agora - p.vista) > ESPERA) { a.partes[g] = null; fechaImagem(p.img); } }
  for (const [, a] of FOLHAS) if (a.pronta && a.img.close && !a.dobrando && agora - a.vista > 12) dobra(a);
  if (FOLHAS.size <= MAX) return;
  const velhas = [...FOLHAS].filter(([, a]) => (a.pronta || a.falhou) && Math.abs(agora - a.vista) > (FOLHAS.size > MAX * 1.8 ? 2 : FOLHAS.size > MAX * 1.5 ? 4 : ESPERA)).sort((x, y) => x[1].vista - y[1].vista);
  for (const [n, a] of velhas.slice(0, FOLHAS.size - MAX)) { FOLHAS.delete(n); fechaImagem(a.img); if (a.partes) for (const g in a.partes) if (g && a.partes[g]) fechaImagem(a.partes[g].img); }
}
// quem só anda e conversa não tem todos os quadros: correr usa o passo, e o susto usa o parado
export function quadro(a, q, linha) {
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
const SEM = { mao: [0, 0], cab: [0, 0], cos: [0, 0] };
export const ancora = (a, q, linha) => { if (!a.info.ancoras) return SEM; const l = a.info.ancoras[a.linhas[linha]]; return l[q] || l['passo' + q.slice(5)] || l.parado; };
// sobe: quanto a parte de cima do corpo (da cintura para cima) sai do lugar: -1 respirando, positivo mancando
export function desenha(g, a, k, x, y, sobe = 0) {
  if (k.vira) { g.save(); g.translate(2 * Math.round(x), 0); g.scale(-1, 1); const k2 = k.slice(0, 6); k2.img = k.img; desenha(g, a, k2, Math.round(x), y, 0); g.restore(); return; }
  const [sx, sy, w, h, dx, dy] = k, im = k.img || a.img, d = a.d, X = x + (dx - a.ox) / d, Y = y + (dy - a.oy) / d, corte = Math.min(h, Math.round(a.oy - 74 * d - dy));
  if (!sobe || corte <= 0) { g.drawImage(im, sx, sy, w, h, X, Y, w / d, h / d); return; }
  const c0 = sobe < 0 ? Math.max(0, corte + sobe * d) : corte;   // ao subir, repete uma linha para não abrir fresta
  if (h > c0) g.drawImage(im, sx, sy + c0, w, h - c0, X, Y + c0 / d, w / d, (h - c0) / d);
  g.drawImage(im, sx, sy, w, corte, X, Y + sobe, w / d, corte / d);
}
