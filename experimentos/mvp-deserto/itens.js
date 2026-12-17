// Rahal, mini teste: itens, mochila (lista com quantidades), lojas e ícones em pixel art feitos por código.
// A sucata é o dinheiro. Números só aparecem nos menus (mochila e loja), nunca no jogo.

export const ITENS = {
  cantil: { nome: 'Cantil', desc: 'Leva quatro goles de água. Enche no poço e na torneira da cisterna.', usa: 'beber' },
  pao: { nome: 'Pão', desc: 'Pão duro de farinha de cacto. Mata bem a fome.', usa: 'comer', fome: 0.38 },
  carne: { nome: 'Carne seca', desc: 'Salgada. Mata muita fome, mas dá um pouco de sede.', usa: 'comer', fome: 0.55, sede: 0.08 },
  tamaras: { nome: 'Tâmaras', desc: 'Doces e molhadas. Matam um pouco de fome e de sede.', usa: 'comer', fome: 0.2, sede: -0.08 },
  trapos: { nome: 'Trapos', desc: 'Pano para enfaixar um corte e parar o sangue.', usa: 'enfaixar' },
  lampiao: { nome: 'Lampião de mão', desc: 'Ilumina em volta à noite. Mas quem está no escuro te vê de longe.', usa: 'acender' },
  faca: { nome: 'Faca', desc: 'Sua faca de sempre. Corta e faz sangrar.', usa: null },
  ferramentas: { nome: 'Caixa de ferramentas', desc: 'A caixa vermelha da Zuleica. Pesa.', usa: null },
  engrenagem: { nome: 'Engrenagem boa', desc: 'Inteira, sem dente quebrado. A Dona Celeste precisa de uma.', usa: null },
};

// lojas: o que cada um vende e por quanto (em sucata)
export const LOJAS = {
  zuleica: { nome: 'Ônibus do Posto 7', vende: [['pao', 2], ['trapos', 2], ['cantil', 5], ['lampiao', 7]] },
  celeste: { nome: 'Barraca da Cisterna', vende: [['tamaras', 1], ['pao', 2], ['carne', 3], ['trapos', 2]] },
};

export const novaMochila = () => ({ itens: { faca: 1, trapos: 1, pao: 1 }, agua: 0, sucata: 0, lampiaoAceso: false });
export const tem = (m, id) => (m.itens[id] || 0) > 0;
export function poe(m, id, n = 1) { m.itens[id] = (m.itens[id] || 0) + n; if (id === 'cantil' && m.itens.cantil > 1) m.itens.cantil = 1; }
export function tira(m, id, n = 1) { m.itens[id] = Math.max(0, (m.itens[id] || 0) - n); if (!m.itens[id]) delete m.itens[id]; }
export const lista = m => Object.keys(ITENS).filter(id => tem(m, id));

// ---------- ícones 16x16 desenhados com caracteres (cada letra é uma cor) ----------
const PAL = {
  k: '#1c130b', w: '#f4ead2', g: '#5e6a52', G: '#7a8a6a', t: '#2a2a28', b: '#c8964e', B: '#e6bc76', d: '#8a5e2e',
  r: '#7a2e22', R: '#a8462e', p: '#c4b48c', P: '#e0d4b0', m: '#a4a49c', M: '#d8d8d0', y: '#ffd860', o: '#8e4c2a', O: '#b0703c',
  v: '#6e3a5a', V: '#9a5a7e', e: '#4a3424', a: '#3c8cb0', A: '#bfe6f0',
};
const DESENHOS = {
  cantil: ['......tt........', '.....tttt.......', '......gg........', '....gGGGGg......', '...gGGGGGGg.....', '...gGGGGGGg.....', '...eeeeeeee.....', '...gGGGGGGg.....', '...gGGGGGGg.....', '...gGGGGGGg.....', '...eeeeeeee.....', '...gGGGGGGg.....', '....gggggg......'],
  pao: ['................', '................', '....bbbbbb......', '..bBBBBBBBBb....', '.bBBdBBBdBBBb...', '.bBBBBdBBBBBb...', 'bBdBBBBBBdBBBb..', 'bBBBBBBBBBBBBb..', '.bbbbbbbbbbbb...', '..dddddddddd....'],
  carne: ['................', '...rr...........', '..rRRrr.........', '..rRRRRrr.......', '...rRwRRRrr.....', '....rRRwRRRr....', '.....rrRRRRRr...', '.......rrRRRr...', '.........rrr....'],
  tamaras: ['................', '.......e........', '......e.e.......', '.....vv.vv......', '....vVvvVvv.....', '....vvvvvvv.....', '...vVv.vVvv.....', '...vvv.vvvv.....', '....vv..vv......', '..dddddddddd....', '..dpppppppppd...', '...dddddddd.....'],
  trapos: ['................', '..pp............', '.pPPpp..........', '.pPPPPpp........', '..pPpPPPpp......', '...ppPPpPPp.....', '.....ppPPPPp....', '.......pPpPPp...', '........ppPPp...', '..........pp....'],
  lampiao: ['......kk........', '.....k..k.......', '.....mmmm.......', '....mMMMMm......', '....mwyywm......', '....mwyywm......', '....mwyywm......', '....mMMMMm......', '.....mmmm.......', '....mmmmmm......'],
  faca: ['...........mm...', '..........mMm...', '.........mMm....', '........mMm.....', '.......mMm......', '......mMm.......', '.....mmm........', '....ee..........', '...ee...........', '..ee............'],
  ferramentas: ['................', '.....mmmmm......', '.....m...m......', '..rrrrrrrrrrr...', '..rRRRRRRRRRr...', '..rRRRRmRRRRr...', '..rrrrrmrrrrr...', '..rRRRRRRRRRr...', '..rrrrrrrrrrr...'],
  engrenagem: ['......mm........', '...m.mMMm.m.....', '...mmMMMMmm.....', '..mMMMmmMMMm....', 'mmMMm....mMMmm..', '.mMMm....mMMm...', 'mmMMm....mMMmm..', '..mMMMmmMMMm....', '...mmMMMMmm.....', '...m.mMMm.m.....', '......mm........'],
  sucata: ['................', '..........mM....', '...oo....mMm....', '..oOOo..mMm.....', '.oOOOOooMm......', '.oOOOOOOOoo.....', 'ooOOmMMOOOOo....', 'oOOOmMMOOOOOo...', '.ooooooooooo....'],
};
export const ICONE = {};
for (const [id, linhas] of Object.entries(DESENHOS)) {
  const c = document.createElement('canvas'); c.width = 16; c.height = 16;
  const g = c.getContext('2d');
  const top = Math.floor((16 - linhas.length) / 2);
  linhas.forEach((l, y) => [...l].forEach((ch, x) => { if (PAL[ch]) { g.fillStyle = PAL[ch]; g.fillRect(x, y + top, 1, 1); } }));
  ICONE[id] = c;
  ICONE[id].url = c.toDataURL();
}
