// Gente com cara própria: folhas do Blender com o dobro dos pixels (sprite-detalhado/gente*.py), uma por personagem.
// Cada folha pesa uns 20 MB aberta, então só fica na memória a de quem está por perto; até ela chegar (ou se o quadro
// não existe nela, como um golpe de quem só conversa), quem chama desenha a folha comum da raça.
const PASTA = 'arte/gente/', V = '?v=55', MAX = 16, ESPERA = 20;   // quantas folhas guardar, e segundos sem ver antes de soltar
export const COM_ARTE = new Set(['anselmo', 'bento', 'celeste', 'cobrador', 'dimas', 'iris', 'ishka', 'joana', 'joca', 'kesh', 'lauro', 'lua',
  'mirela', 'odete', 'osha', 'ruco', 'rukh', 'sira', 'tesh', 'tobias', 'tonha', 'vela', 'zuleica',
  'sesh', 'varo', 'nila', 'oru', 'nair', 'onofre', 'ruk', 'dalva', 'jari', 'ubaldo', 'cidalia', 'quirino', 'poupado',
  'ravi', 'brita', 'pequi', 'guarda_ferrugem', 'guarda_pf', 'escolta', 'corrente_a', 'corrente_b', 'raspador', 'bandido1', 'bandido2', 'bandido3', 'dente', 'brasa', 'capataz',
  'cao_velho', 'mao_torta', 'viuva', 'ilario', 'ze_faisca', 'ticao', 'riscado', 'ferreiro', 'tecela', 'benzedeira', 'aguadeiro', 'oleiro', 'cantora', 'catador', 'anciao', 'ferido', 'fagulha', 'borralho', 'cinza', 'carvao', 'rato', 'selvagem', 'mascate', 'peregrino', 'mestre_caravana', 'carregador', 'carregadora', 'caravaneiro']);
const FOLHAS = new Map();   // nome -> { pronta, img, info..., vista }
export const estado = () => [...FOLHAS].map(([n, a]) => [n, !!a.pronta]);

export function pede(nome, agora) {   // devolve a folha se já chegou; senão manda buscar
  let a = FOLHAS.get(nome);
  if (!a) {
    a = { pronta: false, vista: agora }; FOLHAS.set(nome, a);
    const img = new Image(); img.src = PASTA + nome + '.png' + V;
    Promise.all([fetch(PASTA + nome + '.json' + V).then(r => r.json()), img.decode()]).then(([info]) => {
      Object.assign(a, { img, info, d: info.dens, ox: info.pes[0], oy: info.pes[1], linhas: info.linhas, pronta: true, col: Object.fromEntries(info.colunas.map((c, i) => [c, i])) });
    }).catch(() => { a.falhou = true; });   // sem a folha, fica o desenho comum
  }
  a.vista = agora;
  return a.pronta ? a : null;
}
export function solta(agora) {   // esquece quem ficou para trás
  if (FOLHAS.size <= MAX) return;
  const velhas = [...FOLHAS].filter(([, a]) => (a.pronta || a.falhou) && Math.abs(agora - a.vista) > ESPERA).sort((x, y) => x[1].vista - y[1].vista);
  for (const [n] of velhas.slice(0, FOLHAS.size - MAX)) FOLHAS.delete(n);
}
// quem só anda e conversa não tem todos os quadros: correr usa o passo, e o susto usa o parado
export function quadro(a, q, linha) {
  let c = a.col[q];
  if (c === undefined && q.startsWith('corre')) c = a.col['passo' + q.slice(5)];
  if (c === undefined && (q === 'dano' || q === 'bloqueio')) c = a.col.parado;
  return c === undefined ? null : a.info.quadros[linha + ',' + c] || null;
}
export const ancora = (a, q, linha) => { const l = a.info.ancoras[a.linhas[linha]]; return l[q] || l['passo' + q.slice(5)] || l.parado; };
// sobe: quanto a parte de cima do corpo (da cintura para cima) sai do lugar: -1 respirando, positivo mancando
export function desenha(g, a, k, x, y, sobe = 0) {
  const [sx, sy, w, h, dx, dy] = k, d = a.d, X = x + (dx - a.ox) / d, Y = y + (dy - a.oy) / d, corte = Math.min(h, Math.round(a.oy - 74 * d - dy));
  if (!sobe || corte <= 0) { g.drawImage(a.img, sx, sy, w, h, X, Y, w / d, h / d); return; }
  const c0 = sobe < 0 ? Math.max(0, corte + sobe * d) : corte;   // ao subir, repete uma linha para não abrir fresta
  if (h > c0) g.drawImage(a.img, sx, sy + c0, w, h - c0, X, Y + c0 / d, w / d, (h - c0) / d);
  g.drawImage(a.img, sx, sy, w, corte, X, Y + sobe, w / d, corte / d);
}
