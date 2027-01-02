// Rahal: saves com número de versão desde o primeiro dia, 3 espaços, exportar e importar como texto.
// Quando o formato mudar, suba SAVE_V e escreva em MIGRA[v] a conversão da versão v para a v+1.
import { esticaVelha as estica, migraV46, MUDOU, CEL, GW as GW28, GH as GH28, GWS, GHS } from './mundo.js?v=95';
import { leva } from './regioes.js?v=95';
export const SAVE_V = 36;
const GW = 200, GH = 140, GWN = 500, GHN = 340;   // o mapa de papel até a v11 e até a v27 (as conversões antigas contam com eles)
// o que já foi visto, guardado curto: quantas células seguidas cobertas, quantas vistas, quantas cobertas...
export function encurta(a) { const r = []; let v = 0, n = 0; for (let i = 0; i < a.length; i++) { const b = a[i] ? 1 : 0; if (b === v) n++; else { r.push(n.toString(36)); v = b; n = 1; } } r.push(n.toString(36)); return r.join(','); }
export function estende(s, tam) { const a = new Uint8Array(tam); let i = 0, v = 0; for (const p of String(s || '').split(',')) { const n = parseInt(p, 36) || 0; if (v) a.fill(1, i, i + n); i += n; v ^= 1; } return a; }
// v1 -> v2: a mochila virou grade (estilo Kenshi) com equipamento; a faca vai para a mão e o resto para a grade
const TAM = { cantil: [1, 2], pao: [1, 1], carne: [1, 1], tamaras: [1, 1], trapos: [1, 1], lampiao: [1, 2], ferramentas: [2, 2], engrenagem: [1, 1] };
export const MIGRA = {
  1: d => {
    const m = d.eu.mochila || { itens: {} }, l = [];
    let x = 0, y = 0;
    for (const [id, q] of Object.entries(m.itens || {})) {
      if (id === 'faca' || !TAM[id]) continue;
      const [w, h] = TAM[id];
      if (x + w > 6) { x = 0; y += 2; }
      if (y + h <= 4) { l.push([id, q, x, y, 0]); x += w; }
    }
    d.eu.corpo = { grade: { gw: 6, gh: 4, l }, eq: { arma1: 'faca', arma2: null, cabeca: null, tronco: null, pernas: null, pes: null, mochila: 'bolsos' },
      sucata: m.sucata || 0, agua: m.agua || 0, lampiaoAceso: !!m.lampiaoAceso };
    delete d.eu.mochila;
    d.bandidos = (d.bandidos || []).map((b, i) => ({ ...b, arma: ['espada', 'porrete'][i] || null }));
    d.v = 2; return d;
  },
  // v2 -> v3: itens podem ter raridade e efeito (objeto no lugar do nome) e o jogo lembra das armas lendárias achadas
  2: d => { d.lendas = d.lendas || {}; d.v = 3; return d; },
  // v3 -> v4: o mapa cresceu (de 22×15 para 100×70 células do mapa de papel); o que já foi visto continua visto
  3: d => {
    const velho = d.visto || '', novo = new Array(100 * 70).fill('0');
    for (let y = 0; y < 15; y++) for (let x = 0; x < 22; x++) if (velho[y * 22 + x] === '1') novo[y * 100 + x] = '1';
    d.visto = novo.join(''); d.v = 4; return d;
  },
  // v4 -> v5: o dinheiro deixou de ser sucata e virou cunhas (a sucata agora é um material da mochila)
  4: d => { const c = d.eu.corpo; c.cunhas = c.sucata || 0; delete c.sucata; d.v = 5; return d; },
  // v5 -> v6: o mapa dobrou e os lugares se afastaram; tudo o que tem posição vai junto com o seu lugar
  5: d => {
    const m = o => { if (o && Number.isFinite(o.x) && Number.isFinite(o.y)) [o.x, o.y] = estica(o.x, o.y); };
    m(d.eu); m(d.cao); m(d.joca); (d.bandidos || []).forEach(m); (d.noChao || []).forEach(m); (d.fogueiras || []).forEach(m);
    const velho = d.visto || '', novo = new Array(GW * GH).fill('0');
    for (let i = 0; i < velho.length; i++) if (velho[i] === '1') {
      const [x, y] = estica((i % 100 + 0.5) * 200, (Math.floor(i / 100) + 0.5) * 200);
      for (let dy = -1; dy <= 0; dy++) for (let dx = -1; dx <= 0; dx++) { const cx = Math.floor(x / CEL) + dx, cy = Math.floor(y / CEL) + dy; if (cx >= 0 && cy >= 0 && cx < GW && cy < GH) novo[cy * GW + cx] = '1'; }
    }
    d.visto = novo.join(''); d.v = 6; return d;
  },
  // v6 -> v7: atributos e habilidades que sobem com o uso; quem vem de antes começa tudo no nível 1
  6: d => { d.treino = d.treino || {}; d.v = 7; return d; },
  // v7 -> v8 (v46): os lugares do começo se espalharam; quem estava perto de um deles vai junto, e o que já foi visto lá continua visto
  7: d => {
    const m = o => { if (o && Number.isFinite(o.x) && Number.isFinite(o.y)) [o.x, o.y] = migraV46(o.x, o.y); };
    if (!(d.eu && d.eu.sub)) m(d.eu);
    if (d.cao) m(d.cao); if (d.joca && !d.joca.sub) m(d.joca); if (d.merc && !d.merc.sub) m(d.merc);
    (d.bandidos || []).forEach(m); (d.noChao || []).forEach(m); (d.fogueiras || []).forEach(m); (d.carcacas || []).forEach(c => { if (!c.sub) m(c); });
    if (typeof d.visto === 'string') {
      const v = d.visto.split(''), cel = (x, y) => Math.floor(y / CEL) * GW + Math.floor(x / CEL);
      for (const { de, para } of MUDOU) {
        if (v[cel(de[0], de[1])] !== '1') continue;
        for (let dy = -1000; dy <= 1000; dy += CEL) for (let dx = -1000; dx <= 1000; dx += CEL) {
          if (dx * dx + dy * dy > 1e6) continue;
          const x = para[0] + dx, y = para[1] + dy; if (x >= 0 && y >= 0 && x < GW * CEL && y < GH * CEL) v[cel(x, y)] = '1';
        }
      }
      d.visto = v.join('');
    }
    d.v = 8; return d;
  },
  // v8 -> v9 (v53, o Sal Branco): o mercado de cada lugar e a conta dos Filhos do Sal; antes ninguém conhecia as Fendas
  8: d => { d.mercado = d.mercado || {}; d.fendas = d.fendas || { conf: 0 }; d.v = 9; return d; },
  // v9 -> v10 (v54, as Estradas): três grupos novos na fama; a dos Filhos do Sal continua sendo a confiança das Fendas
  9: d => { d.rep = { guilda: 0, peregrinos: 0, ...(d.rep || {}) }; d.v = 10; return d; },
  // v10 -> v11 (v55, o mundo que muda): cada lugar tem um dono. Quem já tinha derrubado o Brasa começa com o acampamento vazio
  10: d => {
    const q = d.q || {}, dia = d.dia || 1, caiu = q.chefe >= 2 || !!((d.bandidos || [])[3] || {}).caido, l = (dono, forca = 0.6, prox = 0) => ({ dono, forca, desde: dia, prox });
    d.donos = { l: { acampamento: caiu ? l('vazio', 0, dia + 3) : l('brasa', 0.7), encruzilhada: l('vazio', 0, dia + 5), tuneis: q.capataz ? l('vazio', 0, dia + 5) : l('correntes', 0.8), raspagem: (d.fendas || {}).canta ? l('fendas') : l('correntes') },
      brasaCaiu: caiu ? Math.max(1, dia - 1) : 0, nome: 0, novas: [], fugidos: [], volta: null, cumpriu: 0 };
    d.v = 11; return d;
  },
  // v11 -> v12 (v56, o mapa maior): os túneis desceram para fora do mapa, e quem estava lá desce junto; o mapa de papel cresceu
  11: d => {
    const no = (x, y) => x > 30400 && x < 39600 && y > 20400 && y < 27600;
    const desce = o => { if (!o || typeof o !== 'object') return; if (Number.isFinite(o.x) && Number.isFinite(o.y) && no(o.x, o.y)) o.y += 50000; for (const k in o) if (typeof o[k] === 'object') desce(o[k]); };
    desce(d);
    const velho = d.visto || '', novo = new Uint8Array(GWN * GHN), sub = new Uint8Array(GWS * GHS);
    for (let i = 0; i < velho.length; i++) if (velho[i] === '1') { const x = i % GW, y = Math.floor(i / GW); if (no(x * CEL + 100, y * CEL + 100)) sub[(y - 102) * GWS + x - 152] = 1; else novo[y * GWN + x] = 1; }
    d.visto = encurta(novo); d.vistoSub = encurta(sub); d.v = 12; return d;
  },
  // v12 -> v13 (v57, o dinheiro): caixa das lojas, cofre, banca e dívida começam do zero; cunhas e coisas ficam como estavam
  12: d => { d.din = null; d.v = 13; return d; },
  13: d => { d.cinz = null; d.v = 14; return d; },
  14: d => { d.arca = null; d.v = 15; return d; },   // v60: A Arca
  15: d => { d.dest = null; d.lemb = null; d.v = 16; return d; },   // v61: o que cada queda deixa, e o diário que lembra
  16: d => { d.verde = null; d.v = 17; return d; },   // v62: O Verde
  18: d => { d.dunas = null; d.v = 19; return d; },   // v64: o Mar de Dunas
  19: d => { d.funda = null; d.v = 20; return d; },   // v65: o norte do Sal Branco
  20: d => { d.itn = null; d.v = 21; return d; },   // v66: covas, armações largadas, mudas plantadas, chá e algemado
  // v66 -> v67: as habilidades novas. Nada se perde: Arremesso vinha com o Arco, e o martelo e a bigorna, com a Força
  21: d => { const t = d.treino = d.treino && typeof d.treino === 'object' ? d.treino : {}, meio = k => Math.max(1, (+t[k] || 1) / 2); t.arremesso = meio('arco'); t.constroi = meio('forca'); t.forja = meio('forca'); d.hab = null; d.v = 22; return d; },
  // v67 -> v68: o Sarko com corpo próprio. Save antigo: ele começa com a roupa de sempre e um cantil cheio (joca.js, le)
  22: d => { if (d.joca && typeof d.joca === 'object') delete d.joca.eq; d.v = 23; return d; },
  // v68 -> v69: na jaula do Brasa estava o Sarko, um Escamado. Ele fica com tudo o que o Joca tinha e já sabia; o diário troca o nome
  23: d => { for (const l of Array.isArray(d.lemb) ? d.lemb : []) if (l && typeof l.t === 'string') l.t = l.t.replace(/\bJoca\b/g, 'Sarko'); d.v = 24; return d; },
  // v69 -> v70: o Joca está na jaula do Covil, longe no sul. Em save antigo ele começa preso lá, para quem quiser achar
  24: d => { delete d.joca2; d.v = 25; return d; },
  // v70 -> v71: o que os companheiros acham, as conversas e os rivais com nome. Quem fugiu de você na v55 entra nos rivais (rivais.js)
  25: d => { d.gv = null; d.riv = null; d.v = 26; return d; },
  // v71 -> v72: quem cai apaga e pode ser preso (cativos.js). Quem já ia algemado, ou o rival de mãos atadas, continua com você
  26: d => {
    const c = { l: [], n: 0 }; d.cat = c; if (d.itn && d.itn.alg) c.alg = 1; if (d.itn) delete d.itn.alg;
    const v = d.riv && d.riv.visita, r = v && v.preso && Array.isArray(d.riv.l) && d.riv.l.find(r => r.id === v.id);
    if (r) { d.riv.l.splice(d.riv.l.indexOf(r), 1); d.riv.visita = null; c.n = 1; c.l.push({ id: 1, a: 0, o: ['r', r], rank: 'rival', jeito: 'orgulhoso', nome: r.nome, arte: r.arte, folha: 'andarilho', onde: 'mao', no: v.preso === 1 ? 'algemas' : 'trapos', ate: d.dia * 1440 + d.min + 360, dia: d.dia, conf: 0, fome: 0, sede: 0, x: 0, y: 0 }); }
    d.v = 27; return d;
  },
  // v72 -> v73: as regiões se afastaram e o deserto cresceu no meio. Tudo o que estava numa região vai com ela, até o que você já viu
  27: d => {
    const b = d.base, p0 = b && Number.isFinite(b.x) ? leva(b.x, b.y) : null, bx = p0 && p0[0] - b.x, by = p0 && p0[1] - b.y, naBase = (x, y) => p0 && Math.abs(x - b0.x) < 1500 && Math.abs(y - b0.y) < 1200, b0 = b && { x: b.x, y: b.y };
    const vai = (x, y) => naBase(x, y) ? [x + bx, y + by] : leva(x, y);   // o acampamento não se parte
    const move = o => {
      if (!o || typeof o !== 'object') return;
      for (const [a, c] of [['x', 'y'], ['gx', 'gy']]) if (Number.isFinite(o[a]) && Number.isFinite(o[c])) [o[a], o[c]] = vai(o[a], o[c]);
      for (const k of Object.keys(o)) if (typeof o[k] === 'object') move(o[k]); else if (/^\d+,\d+$/.test(k)) { const v = o[k], n = vai(...k.split(',').map(Number)).join(','); if (n !== k) { delete o[k]; o[n] = v; } }
    };
    move(d);
    const velho = estende(d.visto, GWN * GHN), novo = new Uint8Array(GW28 * GH28);
    for (let i = 0; i < velho.length; i++) if (velho[i]) { const [x, y] = leva((i % GWN + 0.5) * CEL, (Math.floor(i / GWN) + 0.5) * CEL), cx = Math.floor(x / CEL), cy = Math.floor(y / CEL); if (cx < GW28 && cy < GH28) novo[cy * GW28 + cx] = 1; }
    d.visto = encurta(novo); d.v = 28; return d;
  },
  // v74: o Vazio e as notas dos mapas. Estrada que você já tinha comprado ganha tudo o que se sabe dela
  28: d => { d.vaz = null; const c = d.cart; if (c && c.r) { c.n = {}; for (const k in c.r) c.n[k] = 'pbv'; } d.v = 29; return d; },
  30: d => { d.vp = null; d.cobre = null; d.v = 31; return d; },   // 26/12/2026: a Vila na Pedra viva, a mina de cobre e a cidade velha
  31: d => { d.reg = null; d.v = 32; return d; },   // 26/12/2026: as cinco regiões vivas
  32: d => { d.com = null; d.fac = null; d.solo = null; d.v = 33; return d; },   // 29/12/2026: os três caminhos (caravana, facções, solo)
  // 31/12/2026: a escolta, as marcas no mapa e o respeito. Quem já era bom de briga não volta a ser um estranho: a conta sai do que treinou
  35: d => { d.memb = null; d.v = 36; return d; },   // 01/01/2027: perder um braço ou uma perna (membros.js)
  34: d => { if (d.eu) d.eu.cara = null; d.pes = null; d.v = 35; return d; },   // 31/12/2026: a criação de personagem. Quem vem de antes fica com a cara de sempre, e o barbeiro muda tudo uma vez, de graça
  33: d => { const t = d.treino || {}; let n = 0; for (const k of ['lamina', 'lanca', 'clava', 'arco', 'bloqueio', 'esquiva']) n += Math.max(0, (+t[k] || 0) - 3) * 1.6; d.resp = { n: Math.round(Math.min(45, n)) }; d.esc = null; d.marcas = []; d.v = 34; return d; },
  29: d => { d.bio = null; d.v = 30; return d; },   // 26/12/2026: o que cada bioma vende e as casas de alugar longe
  17: d => { d.base = null; d.v = 18; return d; },   // v63: a base
    // v59: As Cinzas
};
const CHAVE = n => 'rahal-mvp-espaco' + n;

export function converte(d) {
  if (!d || typeof d !== 'object' || typeof d.v !== 'number') throw new Error('não é um save do Rahal');
  if (d.v > SAVE_V) throw new Error('save de uma versão mais nova');
  while (d.v < SAVE_V) { if (!MIGRA[d.v]) throw new Error('sem conversão da versão ' + d.v); d = MIGRA[d.v](d); }
  if (!d.eu || typeof d.eu !== 'object' || !Number.isFinite(d.eu.x) || !Number.isFinite(d.eu.y)) throw new Error('save sem o personagem');
  const c = d.eu.corpo; if (!c || typeof c !== 'object' || !c.grade || !Array.isArray(c.grade.l) || !c.eq || !d.eu.need) throw new Error('save pela metade');
  for (const k of ['min', 'dia']) { d[k] = Number(d[k]); if (!Number.isFinite(d[k])) throw new Error('save pela metade'); }
  c.cunhas = Number(c.cunhas) || 0;
  return d;
}
// devolve false quando o navegador não deixou gravar (sem espaço, janela anônima): quem chama avisa, e o save de antes continua inteiro
export function grava(n, dados) {
  const d = { ...dados, v: SAVE_V, quando: Date.now() };
  try { localStorage.setItem(CHAVE(n), JSON.stringify(d)); if (n !== AUTO) localStorage.setItem('rahal-mvp-ultimo', String(n)); } catch (e) { return false; }
  return d;
}
export const AUTO = 'auto';   // o espaço do salvamento automático: fora dos três, que só você grava
export function le(n) {
  const s = localStorage.getItem(CHAVE(n));
  if (!s) return null;
  try { return converte(JSON.parse(s)); } catch (e) { return null; }
}
// o jogo mais novo, entre os três e o automático
export const ultimo = () => { let m = 0, q = -1; for (const n of [Number(localStorage.getItem('rahal-mvp-ultimo')) || 0, 1, 2, 3, AUTO]) { const d = n && le(n), t = d && (d.quando || 0); if (d && t > q) { q = t; m = n; } } return m; };
// há alguma coisa escrita ali, mas não dá para ler: o menu avisa, em vez de dizer que está vazio
export const quebrado = n => !!localStorage.getItem(CHAVE(n)) && !le(n);
export const texto = n => (localStorage.getItem(CHAVE(n)) || '').replace(/,"foto":"data:image[^"]*"/, '');   // o retratinho do menu não vai junto: o jogo desenha de novo
// save que veio de fora é texto de outra pessoa: nenhuma frase dele pode virar página
const limpo = o => { if (typeof o === 'string') return o.replace(/[<>]/g, ''); if (o && typeof o === 'object') for (const k of Object.keys(o)) { const v = limpo(o[k]); if (/[<>]/.test(k)) delete o[k]; else o[k] = v; } return o; };
export const confere = txt => converte(limpo(JSON.parse(txt)));
export function importa(n, txt) {
  const d = confere(txt);   // joga erro se não for um save válido
  localStorage.setItem(CHAVE(n), JSON.stringify(d));
  return d;
}
// resumo do espaço para o menu (aqui pode ter número: é menu)
export function resumo(n) {
  const d = le(n);
  if (!d) return quebrado(n) ? 'não deu para ler' : 'vazio';
  const h = Math.floor(d.min / 60), m = Math.floor(d.min % 60);
  return `${d.eu.cara && d.eu.cara.nome ? d.eu.cara.nome.replace(/[<>&]/g, '') + ' · ' : ''}dia ${d.dia}, ${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')} · ${d.eu.corpo.cunhas} cunhas`;
}
