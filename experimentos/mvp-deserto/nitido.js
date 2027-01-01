// Rahal, mini teste: as construções nítidas (dobro da resolução), carregadas só quando estão perto.
// Os desenhos pequenos de arte/ continuam na memória desde a abertura: são a base do mapa (tamanho, pé, colisão) e o que aparece
// enquanto o grande não chega. Os grandes ficam em arte/nitido/NOME.png, com tamanho e pé em arte/nitido/cenario.json (fazer_nitido.py).
//
// PARA PÔR UMA PEÇA NOVA NO JOGO: desenhe em arte/nitido/ e, depois do sim do Caio, escreva o nome dela em NITIDAS. Só isso.
// O jogo descobre sozinho quantos pontos do desenho cabem em cada ponto do mundo, comparando com o tamanho da peça pequena.
// NO_TAMANHO: as sete que entram com um ponto do desenho por ponto do mundo. Elas tomam o lugar das pequenas já na abertura (jogo.js),
// com o tamanho, o pé e o raio de arte/nitido/cenario.json: pesam o mesmo que as antigas esticadas, e valem também na opção leve.
export const NO_TAMANHO = ['casa_barro', 'casa_chapa', 'casa_sobrado', 'casa_cupula', 'galpao', 'muro_barro', 'portal'];
export const NITIDAS = ['caixa_dagua', 'poco', 'cisterna', 'nave', 'estabulo', 'onibus', 'tenda', 'chamine', 'casa_queimada', 'fornalha', 'casa_rocha', 'muro_rombo',
  'muro_forte', 'barraco1', 'barraco2', 'barraco3', 'portao_forte', 'ruina_porta', 'ruina_escada', 'ruina_mao', 'ruina_sino', 'cais',
  'fonte', 'muro_branco', 'boca_mina', 'maquina_parada', 'farol', 'portao_arca', 'predio_engolido', 'almirante', 'arca_naves',
  'mesa_serra', 'predio_farmacia', 'arvore_mae', 'predio_hotel', 'predio_bomba', 'escada_corda', 'pedra_troca', 'laco', 'pilha_toras', 'toco', 'mato_alto', 'poca', 'rede', 'quadro_chaves', 'estante_frascos', 'bomba_roda',
  'tenda_povo', 'lombo_duna', 'estaca_azul', 'laje_duna', 'carroca_enterrada', 'bau_duna', 'ferro_duna', 'fardo_povo', 'poco_seco',
  'lamparina_farol', 'lamparina_acesa', 'parede_rosa', 'farol_dentro', 'escada_mina', 'escada_sobe', 'escora', 'vagonete_sal',
  'bar_pedra', 'roldana', 'curral', 'mirante_pedra', 'casa_velha',
  'palafita', 'canoa', 'mesa_remedio', 'cama_hospital', 'casa_cinza', 'forno_vila', 'ima', 'porao_casco', 'guindaste', 'casco_navio', 'cano', 'lastro', 'barraca_feira', 'poste_lanterna', 'casa_monge', 'antena', 'radio_vigilia', 'porta_maquina', 'gerador',
  'cadeira_barbeiro'];

const V = '?v=92', PASTA = 'arte/nitido/';
const LONGE = 1400, GUARDA = 20, TETO = 120;   // até onde pedir (além da tela), segundos guardado depois de ficar longe, limite em megas
const FAIXA = 90000;   // pontos tratados por quadro quando o desenho troca de cor (o jogo não engasga)

// ler: de que peça é esta imagem ('casa_azul#baia' = a peça e a região que pinta a areia do pé); cores: o que terras.js faz com ela
export function criaNitido({ cen, IMG, TINGE, pintaRegiao, tela }) {
  let info = null;
  const DE = new WeakMap(), PRONTAS = new Map(), quadro = () => new Promise(r => requestAnimationFrame(r));
  let fila = Promise.resolve(), t0 = 0;
  const chegou = NITIDAS.length ? fetch(PASTA + 'cenario.json' + V).then(r => r.json()).then(j => { info = {}; for (const n of NITIDAS) if (j.pecas[n]) info[n] = j.pecas[n]; }).catch(() => {}) : null;

  function nomeDe(img) {   // a imagem pequena -> 'nome' ou 'nome#regiao'
    let k = DE.get(img); if (k !== undefined) return k;
    if (img.src && !img.src.includes('/') && img.src.includes('#')) k = img.src; else { k = null; for (const n in IMG) if (IMG[n] === img) { k = n; break; } }
    DE.set(img, k); return k;
  }
  // a peça tem desenho grande? próprio, ou o da peça de onde ela é tingida (as casas azuis e brancas da Arca)
  const origem = nome => !info ? null : info[nome] ? [nome, null] : TINGE[nome] && info[TINGE[nome][0]] ? TINGE[nome] : null;
  const densidade = nome => { const o = origem(nome); return o ? info[o[0]].tam[0] / cen.pecas[nome].tam[0] : 0; };

  async function prepara(k, e) {
    const [nome, regiao] = k.split('#'), [de, cor] = origem(nome), q = info[de], im = new Image(); im.src = PASTA + de + '.png' + V; await im.decode();
    const w = im.width, h = im.height, d = densidade(nome), c = document.createElement('canvas'); c.width = w; c.height = h;
    const g = c.getContext('2d', { willReadFrequently: !!regiao || typeof cor === 'function' }), passo = Math.max(1, Math.floor(FAIXA / w));
    if (typeof cor === 'string') g.filter = cor; g.drawImage(im, 0, 0); g.filter = 'none';
    if (typeof cor === 'function') for (let y = 0; y < h; y += passo) { await quadro(); cor(g, w, h, y, Math.min(h, y + passo)); }
    if (regiao) for (let y = 0; y < h; y += passo) { await quadro(); pintaRegiao(g, w, y, Math.min(h, y + passo), regiao); }
    // a silhueta da sombra sai na metade do tamanho do mundo: esticada no chão ninguém vê a diferença, e pesa quase nada
    const s = document.createElement('canvas'); s.width = Math.ceil(w / d / 2); s.height = Math.ceil(h / d / 2);
    const sg = s.getContext('2d'); sg.drawImage(c, 0, 0, s.width, s.height); sg.globalCompositeOperation = 'source-in'; sg.fillStyle = 'rgb(84, 46, 26)'; sg.fillRect(0, 0, s.width, s.height); s.sombra = true;
    const img = await createImageBitmap(c); c.width = c.height = 0;
    if (PRONTAS.get(k) !== e) { img.close(); return; }   // foi embora enquanto era feita
    Object.assign(e, { img, sil: s, d, px: q.pe[0], py: q.pe[1], ox: q.pe[0] / d, oy: q.pe[1] / d, w: w / d, h: h / d, mb: w * h * 4e-6 });
  }
  const mega = () => { let s = 0; for (const e of PRONTAS.values()) s += (e.mb || 0) + (e.extra || 0); return s; };
  function larga(k, e) { PRONTAS.delete(k); if (e.img) e.img.close(); }

  // duas vezes por segundo: pede as que estão chegando perto e solta as que ficaram para trás
  function passo(coisas, cam, VW, VH, solta = null) {   // solta: uma peça que anda (o lombo do bicho das Dunas), fora da lista do mapa
    if (!info) return; const t = performance.now() / 1000; if (t - t0 < 0.5) return; t0 = t;
    const cx = cam.x + VW / 2, cy = cam.y + VH / 2, quer = new Map();
    const ve = c => {
      if (c.tipo !== 'peca' || c.oculto || !c.img) return; const k = nomeDe(c.img), nome = k && k.split('#')[0]; if (!k || !origem(nome) || densidade(nome) > Math.max(1, tela.dens)) return;
      const v = c.vao || 0, dx = Math.abs(c.x - cx) - VW / 2 - v, dy = Math.abs(c.y - cy) - VH / 2 - v, d = Math.max(dx, dy); if (d < LONGE && !(quer.get(k) <= d)) quer.set(k, d);
    };
    for (const c of coisas) ve(c); if (solta) ve(solta);
    for (const [k, e] of PRONTAS) { if (quer.has(k)) { e.visto = t; e.dist = quer.get(k); } else { e.dist = Infinity; if (t - e.visto > GUARDA) larga(k, e); } }
    let peso = mega();
    if (peso > TETO) for (const [k, e] of [...PRONTAS].sort((a, b) => b[1].dist - a[1].dist)) { if (peso <= TETO || e.dist < 200) break; if (e.img) { peso -= e.mb + (e.extra || 0); larga(k, e); } }
    for (const [k, d] of [...quer].sort((a, b) => a[1] - b[1])) if (!PRONTAS.has(k)) {
      const q = info[origem(k.split('#')[0])[0]]; peso += q.tam[0] * q.tam[1] * 4e-6; if (peso > TETO && d >= 200) break;   // não cabe: fica a pequena
      if (peso > TETO) for (const [k2, e2] of [...PRONTAS].sort((a, b) => b[1].dist - a[1].dist)) { if (peso <= TETO || e2.dist < 200) break; if (e2.img) { peso -= e2.mb + (e2.extra || 0); larga(k2, e2); } }   // abre lugar antes: a mais longe sai
      const e = { visto: t, dist: d }; PRONTAS.set(k, e);
      fila = fila.then(() => PRONTAS.get(k) === e && prepara(k, e)).catch(() => { e.falhou = true; });   // uma de cada vez
    }
  }
  // a versão grande desta imagem, se já chegou: { img, sil, ox, oy, w, h } em pontos do mundo. null = desenhe a pequena
  function da(img) {
    if (img && img.N) return img.N.d <= Math.max(1, tela.dens) ? img.N : null;   // v63: a peça da base já traz a versão nítida
    if (!info || !PRONTAS.size) return null; const k = nomeDe(img), e = k && PRONTAS.get(k);
    return e && e.img && e.d <= Math.max(1, tela.dens) ? e : null;
  }
  return { passo, da, mega, chegou, prontas: () => [...PRONTAS].filter(([, e]) => e.img).map(([k]) => k), estado: PRONTAS };
}
