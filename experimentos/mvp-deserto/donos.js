// Rahal, mini jogo: o mundo que muda (v55). Cada lugar tem um dono, e o dono muda: porque você derrubou alguém, ou
// sozinho, devagar. Quem cai, cai: o Brasa, o Capataz e os procurados não voltam. Quem fugiu lembra de você.
// Nada disto é tarefa: não tem aviso, marca nem lista. Dá para ver (bandeira, fogo, barricada, corpos, gente nova)
// e para ouvir (bar, guardas, caravanas). Regra: nada muda debaixo do nariz do jogador, só longe da vista dele.
// Posto 7, Cisterna, Ponto Final, Posto da Ferrugem e as vilas nunca trocam de mão.
// O jogo passa o que este arquivo precisa por C (contexto). A conta roda uma vez por dia, no amanhecer.
import { LUGAR, TUNEL, ENCRUZILHADA } from './mundo.js?v=70';
import { guarda } from './itens.js?v=70';

// quem entra no fim da lista de quem luta: o herdeiro do bando, o piquete da encruzilhada e quem volta com a cicatriz
export const LUTA_DONOS = [
  { arma: 'maca', x: 700, y: 1500, nome: 'Tição', papel: 'herdeiro', vida: 1.9, roupa: { tronco: 'placas', cabeca: 'lenco', pernas: 'grevas' } },
  ...['lanca', 'porrete'].map((arma, i) => ({ arma, x: 700, y: 1600 + i * 60, nome: 'bandido', papel: 'piquete', vida: 1.1, roupa: { tronco: i ? 'colete' : 'jaqueta', cabeca: 'lenco' } })),
  { arma: 'sabre', x: 700, y: 1750, nome: 'O Riscado', papel: 'marcado', vida: 1.7, roupa: { tronco: 'jaqueta', pernas: 'calca' } },
  ...['porrete', 'arco'].map((arma, i) => ({ arma, x: 700, y: 1800 + i * 60, nome: 'bandido', papel: 'comparsa', vida: 1, roupa: { tronco: 'colete', cabeca: i ? 'capuz' : 'lenco' } })),
];
// os nomes do bando saem do fogo do Brasa. Acabaram os nomes, acabou o bando.
const HERDEIROS = [['Tição', 'maca'], ['Fagulha', 'sabre'], ['Borralho', 'porrete'], ['Cinza', 'lanca'], ['Carvão', 'maca']];
const PERTO = 2600;   // mais perto que isto, o lugar espera o jogador ir embora para mudar
const VALE = { acampamento: ['bando', 'ferrugem', 'moradores'], encruzilhada: ['bando', 'ferrugem'], tuneis: ['correntes2', 'moradores'] };
const ONDE = { acampamento: LUGAR.acampamento, encruzilhada: ENCRUZILHADA, tuneis: TUNEL.boca, raspagem: LUGAR.raspagem };

export function criaDonos(C) {
  const { G, eu, bandidos, cidadaos, gente, dist, R, entre, balao, abreFala, escolhas } = C;
  const D = () => G.donos, L = k => D().l[k], pecas = C.M.donos.pecas;
  const papel = p => bandidos.filter(b => b.papel === p), herdeiro = papel('herdeiro')[0], piquete = papel('piquete'), marcado = papel('marcado')[0], comparsas = papel('comparsa');
  const doBrasa = bandidos.filter(b => b.n < 3 || b.acamp), brasa = bandidos[3], correntes = bandidos.filter(b => b.grupo === 'correntes' && !b.boss && !b.reforco);
  marcado.cicatriz = true; for (const b of doBrasa) b.casa0 = { ...b.casa };

  // ---------- gente nova ----------
  const A = LUGAR.acampamento, E = ENCRUZILHADA, B = TUNEL.boca, S = LUGAR.raspagem;
  const roupa = (camisa, cabelo, c) => ({ camisa: [camisa, 1], cabelo: [cabelo, 1], camo1: [c, 1], camo2: [c, 1.12], camo3: [c, 0.82], camo4: [c, 0.94] });
  const novo = (id, nome, folha, x, y, lugar, de, cam, cab, cal, extra = {}) => C.cid(id, nome, folha, x, y, { oculto: true, alcance: 120, terra: { lugar, de }, roupa: roupa(cam, cab, cal), ...extra });
  const civis = [
    novo('nair', 'Nair', 'zuleica', A.x + 70, A.y + 80, 'acampamento', 'moradores', '#8a5a6a', '#8e8a84', '#5a4a3a', { ela: true }),
    novo('onofre', 'Seu Onofre', 'andarilho', A.x + 240, A.y + 235, 'acampamento', 'moradores', '#6a7a5a', '#b8b0a4', '#54483a', { corpo: C.chapeu('chapeu') }),
    novo('ruk', 'Ruk', 'escamado', A.x + 150, A.y - 160, 'acampamento', 'moradores', '#b08a54', '#1e1612', '#5e4c38'),
    novo('dalva', 'Dalva do Lampião', 'zuleica', B.x + 150, B.y + 110, 'tuneis', 'moradores', '#4e6a7a', '#2a1a12', '#4a3e34', { ela: true, corpo: C.chapeu('lenco') }),
    novo('jari', 'Jari', 'escamado', S.x - 180, S.y + 150, 'raspagem', 'fendas', '#d8ccb0', '#1e1612', '#a49a82'),
  ];
  // quem você deixou fugir e voltou para agradecer
  const poupado = C.cid('poupado', 'Um rosto conhecido', 'andarilho', 0, 0, { oculto: true, alcance: 120, terra: { lugar: null }, roupa: roupa('#7a6248', '#1a1210', '#4e4234') });
  cidadaos.push(...civis, poupado);
  const guardas = [['acampamento', A.x - 250, A.y + 60], ['acampamento', A.x + 120, A.y + 170], ['encruzilhada', E.x - 150, E.y + 110], ['encruzilhada', E.x + 140, E.y + 120]].map(([lugar, x, y], i) =>
    C.npc('Guarda da Ferrugem', 'andarilho', x, y, { usa: 'guarda', alcance: 110, roupa: C.ROUPA_FERRUGEM, n: 4 + i, guarda: true, vidaMax: 2, equilMax: 1.5, equil: 1.5, corpo: C.corpoDeGuarda(i % 2 ? 'espada' : 'lanca', 'capacete'), oculto: true, terra: { lugar, de: 'ferrugem' } }));
  gente.push(...civis, poupado, ...guardas);

  // ---------- o estado (vai no save) ----------
  const nova = () => ({ l: { acampamento: { dono: 'brasa', forca: 0.7, desde: 1, prox: 0 }, encruzilhada: { dono: 'vazio', forca: 0, desde: 1, prox: 6 }, tuneis: { dono: 'correntes', forca: 0.8, desde: 1, prox: 0 }, raspagem: { dono: 'correntes', forca: 0.6, desde: 1, prox: 0 } },
    brasaCaiu: 0, nome: 0, novas: [], fugidos: [], volta: null, cumpriu: 0 });
  function comeca(d) {
    const b = nova(); G.donos = d ? { ...b, ...JSON.parse(JSON.stringify(d)) } : b;
    for (const k in b.l) if (!G.donos.l || !G.donos.l[k]) (G.donos.l = G.donos.l || {})[k] = b.l[k];
    poupado.oculto = true; T = 0;
    vesteHerdeiro();
    if (!d) return arruma(true);
    // quem não deve mais estar de pé (e o corpo já revistado) não aparece ao carregar
    for (const b of bandidos) if (minha(b) && fica(b) && (!b.caido || b.revistado)) sai(b);
    // o Riscado só existe durante a visita dele: ao carregar, ela recomeça outra hora
    if (G.donos.volta) { if (!G.donos.volta.deu) G.donos.fugidos.unshift({ ...G.donos.volta, volta: G.dia + 1 }); G.donos.volta = null; }
    for (const b of [marcado, ...comparsas]) sai(b);
    for (const b of bandidos) b.caiuDia = b.caido && !b.oculto && b.morreuT != null ? Math.floor(b.morreuT) : 0;
    arruma(true);
  }

  // ---------- quem fica no chão ----------
  const minha = b => b.grupo !== 'quartel' && b.grupo !== 'arca' && b.grupo !== 'serra' && (b.n < 4 || b.acamp || correntes.includes(b) || !!b.papel);   // os do Forte são do cinzas.js
  function fica(b) {   // true: este não levanta mais (ou não agora)
    if (!G.donos) return !!b.papel;
    if (b === brasa) return !!D().brasaCaiu;
    if (b.n < 3 || b.acamp) return !['brasa', 'bando'].includes(L('acampamento').dono);
    if (b === herdeiro) return L('acampamento').dono !== 'bando';
    if (b.papel === 'piquete') return L('encruzilhada').dono !== 'bando';
    if (b.papel) return b.grupo !== 'quartel' && b.grupo !== 'arca' && b.grupo !== 'serra';
    if (correntes.includes(b)) return !['correntes', 'correntes2'].includes(L('tuneis').dono);
    return false;
  }
  function sai(b) {
    if (b === brasa && !G.lendas.brasaViva && D().brasaCaiu) { G.lendas.brasaViva = 1; C.largaChao('brasaViva', 1, C.lendaria('brasaViva'), b.x + 20, b.y + 12); }   // ninguém revistou: a maça fica na areia
    C.deixaCorpo(b);
    Object.assign(b, { caido: true, oculto: true, revistado: true, carregado: false, irritado: false, morreuT: null, ia: 'caido', alvoLuta: null, fugiu: 0 }); if (eu.trava === b) eu.trava = null;
  }
  function vesteHerdeiro() { const [nome, arma] = HERDEIROS[Math.min(D().nome, HERDEIROS.length - 1)]; herdeiro.nome = nome; herdeiro.arma0 = arma; }

  // ---------- o desenho segue o dono ----------
  function mostra(c, on) {
    if (c.caixas0 === undefined) { c.caixas0 = c.caixas || null; c.raio0 = c.raio || 0; }
    c.oculto = !on; c.caixas = on ? c.caixas0 : null; c.raio = on ? c.raio0 : 0;
  }
  const longe = k => !k || (eu.sub ? k !== 'tuneis' || dist(eu, LUGAR.tuneis) > 7000 : dist(eu, ONDE[k]) > PERTO);
  function arruma(tudo = false) {   // põe cada peça, pessoa e lutador conforme o dono (só o que está fora da vista)
    const vale = k => tudo || longe(k);
    for (const c of pecas) if (vale(c.lugar)) { const on = c.de.includes(L(c.lugar).dono); if (c.fogo !== undefined) c.fogo = on; mostra(c, on); }
    if (vale('acampamento')) C.M.fogueira.fogo = L('acampamento').dono !== 'vazio';
    for (const n of [...civis, ...guardas]) if (vale(n.terra.lugar)) { const on = L(n.terra.lugar).dono === n.terra.de; if (n.oculto === on) { n.oculto = !on; if (on) Object.assign(n, { x: n.casa0 ? n.casa0.x : n.x, y: n.casa0 ? n.casa0.y : n.y, caido: false, vida: 1, alvoLuta: null }); } n.casa0 = n.casa0 || { x: n.x, y: n.y }; }
    for (const b of bandidos) {
      if (!minha(b) || b === marcado || comparsas.includes(b) || b.ia === 'luta') continue;
      const k = b.n < 4 || b.acamp || b === herdeiro ? 'acampamento' : b.papel === 'piquete' ? 'encruzilhada' : 'tuneis';
      if (!vale(k)) continue;
      if (fica(b)) { if (!b.oculto && !(b.caido && (b === brasa ? D().brasaCaiu : b.caiuDia) === G.dia)) sai(b); }   // quem caiu hoje ainda está lá: dá para voltar e revistar
      else if (b.oculto) {   // chegou gente nova
        if (b === herdeiro) { vesteHerdeiro(); poe(b, A.x + 10, A.y - 10); }
        else if (b.papel === 'piquete') poe(b, E.x + (piquete.indexOf(b) ? 170 : -170), E.y + 90);
        else { const c = b.casa0 || b.casa; poe(b, c.x, c.y); }
      }
    }
  }
  function poe(b, x, y) { C.ergue(b, x, y); if (b.arma0) b.corpo.eq.arma1 = C.sorteia(b.arma0, 2); }

  // ---------- a conta do dia ----------
  const temBando = () => D().nome < HERDEIROS.length;
  // o peso de cada grupo: o que você fez e a fama dele com você. Quem já tem muito chão pesa menos.
  function peso(g) {
    const r = G.rep, tem = Object.values(D().l).filter(l => l.dono === g).length, k = Math.pow(0.55, tem);
    if (g === 'bando') return temBando() ? k * Math.max(0.2, 0.9 + r.bandidos * 1.2) : 0;
    if (g === 'ferrugem') return k * Math.max(0.2, 0.8 + r.ferrugem * 1.2 + (G.q.chefe === 3 ? 0.3 : 0));
    if (g === 'moradores') return k * Math.max(0.2, 0.7 + r.moradores * 1.2 + (G.q.escamados === 2 ? 0.4 : 0));
    if (g === 'correntes2') return k * Math.max(0.3, 0.9 + r.imperio * 0.6);
    return 0;
  }
  function escolhe(lugar, menos) {
    const op = VALE[lugar].filter(g => g !== menos && !(lugar === 'encruzilhada' && g === 'bando' && !['brasa', 'bando'].includes(L('acampamento').dono)) && !(lugar === 'tuneis' && g === 'moradores' && G.q.escamados !== 2));
    let t = op.reduce((s, g) => s + peso(g), 0) * R(); for (const g of op) if ((t -= peso(g)) <= 0) return g;
    return op[op.length - 1];
  }
  function noticia(tipo, lugar, g, de) { D().novas.unshift({ d: G.dia, tipo, lugar, g, de, nome: HERDEIROS[Math.min(D().nome, 4)][0] }); D().novas.length = Math.min(D().novas.length, 4); }
  function toma(lugar, g, forca = 0.5) {
    const l = L(lugar), de = l.dono; if (de === g) return;
    if (lugar === 'acampamento' && de === 'bando') { D().nome++; }   // o herdeiro que perdeu o lugar não volta
    Object.assign(l, { dono: g, forca, desde: G.dia, prox: g === 'vazio' ? G.dia + 3 + (R() * 3 | 0) : 0 });
    if (g !== 'vazio') l.quer = null;
    noticia(g === 'vazio' ? 'caiu' : 'tomou', lugar, g, de);
    if (lugar === 'acampamento' && !['brasa', 'bando'].includes(g) && L('encruzilhada').dono === 'bando') Object.assign(L('encruzilhada'), { dono: 'vazio', forca: 0, desde: G.dia, prox: G.dia + 4 });   // sem acampamento, o piquete debanda
  }
  function corpos(k, n) {   // a briga que você não viu deixa gente no chão: os urubus mostram de longe
    const p = ONDE[k]; for (let i = 0; i < n; i++) { const b = bandidos[i % 3], a = R() * 6.283, d = entre(260, 480); C.deixaCarcaca({ x: p.x + Math.cos(a) * d, y: p.y + Math.sin(a) * d * 0.6, folha: 'bandido', corpo: b.corpo }, C.agoraDia() - entre(0.1, 0.4)); }
  }
  function dia() {
    // 1. o que você já fez
    if (G.q.capataz && L('tuneis').dono === 'correntes' && longe('tuneis')) { toma('tuneis', 'vazio'); L('tuneis').prox = G.dia + 6 + (R() * 4 | 0); }
    if (G.fendas.canta && L('raspagem').dono === 'correntes' && G.dia > G.fendas.canta && longe('raspagem')) toma('raspagem', 'fendas', 0.6);
    // 2. quem caiu longe de casa (fugiu) resolve se volta
    for (const b of bandidos) if (b.fugiu && !b.caido && b.fugiu < G.dia) escapou(b);
    // 3. cada lugar
    for (const [k, l] of Object.entries(D().l)) {
      if (!longe(k)) continue;
      if (l.dono === 'vazio') { if (l.prox && G.dia >= l.prox) { const g = l.quer && peso(l.quer) ? l.quer : escolhe(k); if (g) toma(k, g); } continue; }
      l.forca = Math.min(1, l.forca + 0.03);
      const espera = k === 'encruzilhada' ? 6 : 10;
      if (G.dia - l.desde < espera || k === 'acampamento' && l.dono === 'brasa' || k === 'tuneis' && l.dono === 'correntes' || k === 'raspagem' && l.dono === 'correntes') continue;   // o Brasa, o Capataz e a bomba: só você
      const rival = k === 'raspagem' ? 'correntes2' : escolhe(k, l.dono); if (!rival) continue;
      if (R() > (k === 'encruzilhada' ? 0.14 : 0.09) * (1.4 - l.forca) * (0.6 + peso(rival))) continue;
      const cai = k !== 'raspagem' && R() < 0.75 - l.forca * 0.45;
      corpos(k, cai ? 3 : 2);
      if (cai) { toma(k, 'vazio'); l.prox = G.dia + 1 + (R() * 2 | 0); l.quer = rival; } else { l.forca = Math.max(0.15, l.forca - 0.25); noticia('segurou', k, l.dono, rival); }
    }
    arruma();
  }

  // ---------- o que acontece na hora ----------
  function caiu(o, por) {
    o.fugiu = 0; o.caiuDia = G.dia;
    if (o === brasa) { D().brasaCaiu = G.dia; toma('acampamento', 'vazio'); for (const b of doBrasa) if (!b.caido) { b.ia = 'foge'; b.fugiu = G.dia; b.casa = { x: b.casa.x + 900, y: b.casa.y + 500 }; } }
    else if (o === herdeiro && L('acampamento').dono === 'bando') toma('acampamento', 'vazio');
    else if (o.papel === 'piquete' && piquete.every(b => b.caido)) toma('encruzilhada', 'vazio');
    else if (correntes.includes(o) && L('tuneis').dono === 'correntes2' && correntes.every(b => b.caido)) { toma('tuneis', 'vazio'); L('tuneis').quer = G.q.escamados === 2 ? 'moradores' : null; }
    else if (o === marcado) { D().volta = null; D().cumpriu++; }   // quem cai, cai
  }
  function fugiu(b) { if (!b.grupo || b.grupo === 'estrada') if (!b.cacado && !b.procurado && !b.chefe && b !== herdeiro && !['marcado', 'comparsa'].includes(b.papel)) b.fugiu = G.dia; }
  function escapou(b) {
    b.fugiu = 0; if (D().fugidos.length >= 2) return;
    D().fugidos.push({ arma: C.armaDe0(b), jeito: R() < 0.35 + Math.max(0, G.rep.bandidos) * 0.4 ? 'grato' : 'raiva', volta: G.dia + 2 + (R() * 3 | 0), vezes: 0 });
  }
  let T = 0;
  function passo(dt) {
    T -= dt; if (T > 0) return; T = 1;
    if (!eu.sub) for (const k in ONDE) if (dist(eu, ONDE[k]) < 1300) L(k).sabe = L(k).dono;   // o que você viu fica no mapa
    arruma();
    for (const b of bandidos) if (b.fugiu && !b.caido && b.ia !== 'foge' && b.ia !== 'luta') escapou(b);
    visita();
  }
  const podeVir = () => !eu.sub && !eu.caido && !G.evento && !G.fala && G.torm < 0.3 && C.hora() >= 7 && C.hora() < 18.5 && Object.values(LUGAR).every(l => dist(l, eu) > 1100) && !bandidos.some(b => !b.caido && b.ia === 'luta');
  function visita(ja = false) {
    if (D().volta) {   // está por aqui: vem atrás de você até te achar, ou desiste
      const v = D().volta;
      if (v.jeito === 'raiva') {
        if (marcado.caido) { D().volta = null; return; }
        const d = dist(marcado, eu);
        if (d < 520 && marcado.ia !== 'luta' && !eu.sub && !eu.caido) {
          for (const b of [marcado, ...comparsas]) if (!b.caido) { b.ia = 'luta'; b.viu = 1.4; b.irritado = true; b.raiva = G.t + 30; }
          if (!v.falou) { v.falou = 1; balao(marcado, v.vezes ? 'De novo você. De novo eu.' : ['Lembra de mim? Eu lembro.', 'Olha o que você fez na minha cara.', 'Eu corri. Hoje não corro.'][R() * 3 | 0], 3.5, 0); }
        } else if (marcado.ia !== 'luta') for (const [i, b] of [marcado, ...comparsas].entries()) if (!b.caido) { b.alvo = { x: eu.x + (i - 1) * 60, y: eu.y + 30 }; b.espera = 9; b.casa = { x: b.x, y: b.y }; }
        if (!C.naTela(marcado) && (d > 3200 || eu.caido || G.evento || G.dia > v.dia)) {   // te perdeu, ou já te derrubou: some e guarda a raiva
          for (const b of [marcado, ...comparsas]) sai(b);
          if (++v.vezes < 3) D().fugidos.push({ arma: v.arma, jeito: 'raiva', volta: G.dia + 4 + (R() * 4 | 0), vezes: v.vezes });
          D().volta = null;
        }
      } else if (!C.naTela(poupado) && (v.deu || dist(poupado, eu) > 2600 || G.dia > v.dia)) { poupado.oculto = true; D().volta = null; }
      return;
    }
    const i = D().fugidos.findIndex(f => G.dia >= f.volta); if (i < 0 || !podeVir() || !ja && R() > 0.04) return;
    const f = D().fugidos[i], p = C.lugarAberto(eu, f.jeito === 'raiva' ? 1000 : 900, f.jeito === 'raiva' ? 1250 : 1100); if (!p || C.naTela(p)) return;
    D().fugidos.splice(i, 1); D().volta = { ...f, dia: G.dia };
    if (f.jeito === 'raiva') { [marcado, ...comparsas.slice(0, 1 + (f.vezes > 0 ? 1 : 0))].forEach((b, k) => { C.ergue(b, p.x + k * 70, p.y + k * 34); }); marcado.corpo.eq.arma1 = C.sorteia(f.arma || 'sabre', 2); }
    else Object.assign(poupado, { oculto: false, sub: false, x: p.x, y: p.y, vx: 0, vy: 0 });
  }
  // o tempo pulou (dormiu, desmaiou): quem estava atrás de você perdeu o rastro
  function pula() { if (D().volta && D().volta.jeito === 'raiva' && !marcado.caido) { marcado.ia = 'ronda'; } }

  // ---------- conversas ----------
  const NOME = { bando: 'o bando', brasa: 'o Brasa', ferrugem: 'a Ferrugem', moradores: 'gente de bem', correntes2: 'as Correntes', correntes: 'as Correntes', fendas: 'os Filhos do Sal' };
  const MUITOS = new Set(['correntes', 'correntes2', 'fendas']);
  const LUG = { acampamento: 'o acampamento do leste', encruzilhada: 'a encruzilhada entre o acampamento e o Posto da Ferrugem', tuneis: 'a boca dos túneis da Estação Velha', raspagem: 'a Raspagem, lá no sal' };
  function conte(n) {   // o que se fala de uma mudança, sem mandar ninguém a lugar nenhum
    const k = n.lugar, g = n.g, velho = n.de;
    if (n.tipo === 'segurou') return k === 'raspagem' ? ['As Correntes voltaram na Raspagem de noite. Dizem que os Escamados estavam esperando, e que a areia de lá ficou escura.'] : ['Teve briga ' + LUG[k].replace(/^o /, 'no ').replace(/^a /, 'na ') + '. ' + cap(NOME[velho]) + (MUITOS.has(velho) ? ' tentaram' : ' tentou') + ', e ' + NOME[g] + (MUITOS.has(g) ? ' seguraram.' : ' segurou.'), 'Os urubus agradecem aos dois.'];
    if (g === 'vazio') return k === 'acampamento' ? [velho === 'brasa' ? 'O fogo do acampamento do leste apagou. Ninguém nunca tinha visto aquele fogo apagado.' : 'O acampamento do leste ficou sem dono outra vez.', 'Lugar bom assim não fica vazio. Alguém chega.'] : k === 'tuneis' ? ['Os túneis estão mudos. Quem passa na Estação Velha diz que o vento entra e não encontra ninguém.'] : ['Não tem mais ninguém parando gente na encruzilhada. Por enquanto.'];
    if (k === 'raspagem') return ['A bomba da Raspagem parou, e quem anda lá agora é Escamado, desmontando ferro. Dizem que a loja das Fendas nunca teve tanta coisa.'];
    if (k === 'encruzilhada') return g === 'bando' ? ['Tem barricada na encruzilhada ao norte do acampamento. Pano preto. Quem passa, paga, ou dá a volta.'] : ['A Ferrugem fincou um piquete na encruzilhada. Perguntam seu nome e olham seu sapato.'];
    if (k === 'tuneis') return g === 'moradores' ? ['Tem gente da Vila do Trilho morando na boca dos túneis. Estenderam roupa onde antes penduravam corrente.'] : ['As Correntes voltaram para os túneis da Estação. Sem Capataz. Pior, talvez: com medo de quem manda.'];
    return g === 'bando' ? [n.nome + ' juntou o que sobrou do bando do Brasa e voltou para o acampamento do leste.', 'Diz que o fogo era herança.'] : g === 'ferrugem' ? ['A Ferrugem pôs bandeira no acampamento do leste. Quem comemora esquece que bandeira também cobra.'] : ['Tem varal no acampamento do leste. Varal! Uma tal de Nair abriu um poço lá.'];
  }
  const cap = s => s[0].toUpperCase() + s.slice(1);
  function boato() {   // null quando não há o que contar
    const n = D().novas.filter(n => G.dia - n.d < 9 && !(n.g === 'vazio' && L(n.lugar).dono !== 'vazio')); if (!n.length) return null;
    return conte(n[R() * n.length | 0]);
  }
  function falaGuarda(gd) {
    if (gd.terra) {
      const enc = gd.terra.lugar === 'encruzilhada';
      return G.fama('ferrugem') < -0.15 ? ['Você eu conheço. Passa longe da bandeira.'] : enc ? [['Encruzilhada da Ferrugem. Pode passar. Devagar.'], ['De noite aqui venta areia e bandido. Anda de dia.']][gd.n % 2] : [['Aqui era do Brasa. Ainda acho dente no chão quando varro.'], ['Bandeira nova, mesma areia. Mas agora tem guarda, e guarda come.']][gd.n % 2];
    }
    const n = D().novas.find(n => G.dia - n.d < 7 && (n.g === 'ferrugem' || n.de === 'ferrugem' || n.lugar === 'acampamento')); return n && R() < 0.5 ? conte(n) : null;
  }
  const FALAS = {
    nair: [['Senta. O fogo é de quem chega.', 'Quando a gente veio, o chão ainda tinha corrente. Fiz varal com ela.'], ['Todo mundo dizia que aqui não dava água. Cavei nove dias. No nono, deu.'], ['Perguntam quem morava aqui antes. Eu digo: ninguém.']],
    onofre: [['Fui carregador trinta anos. Agora o que eu carrego é balde, e só até ali.'], ['Você anda feio de cansado. Bebe água, que essa é nossa.']],
    ruk: [['O vento daqui é bom para carne. Seca em um dia.'], ['Se o bando voltar, a gente volta a andar. A gente sabe andar.']],
    dalva: [['Deixo a luz acesa de noite. Quem ficou preso aí dentro ainda acorda achando que está escuro.'], ['A Sesh passou aqui, olhou a escada e não desceu. Deixou um pão.'], ['Lá embaixo é fresco. No calor, vem a vila inteira cochilar onde antes ninguém dormia.']],
    jari: [['Tira o ferro, a areia fecha sozinha. É só ter paciência.'], ['Escuta. Não, para lá. Ali embaixo. Está mais cheia que ontem.'], ['Cada peça dessa bomba vira panela. A Nila fez a conta: dá para cento e quarenta panelas.']],
  };
  function fala(c) {
    if (c === poupado) return falaPoupado();
    const l = FALAS[c.id], i = (G.conversa[c.id] || 0) % l.length, corpo = eu.corpo, dl = G.donos.deu || (G.donos.deu = {}); G.conversa[c.id] = i + 1;
    const lin = c.id === 'nair' && C.jocaPreso() ? [...l[i], 'O escamado da jaula? A gente dá água e comida. O cadeado é que não cede. Se você tiver ferro que preste...'] : l[i];
    abreFala(c.nome, lin, () => escolhas(c.nome, [
      c.id === 'nair' && { txt: 'Um prato de sopa (duas cunhas)', off: corpo.cunhas < 2, porque: 'Faltam cunhas.', f: () => { corpo.cunhas -= 2; if (guarda(corpo.grade, 'sopa', 1)) C.largaChao('sopa', 1); C.som.moeda(); balao(c, 'Come enquanto está quente.'); } },
      c.id === 'nair' && { txt: 'Dormir perto do fogo', f: () => C.dormir(true) },
      c.id === 'jari' && (dl.jari || 0) + 4 <= G.dia && { txt: 'Pedir um pedaço do ferro', f: () => { dl.jari = G.dia; if (guarda(corpo.grade, 'sucata', 3)) C.largaChao('sucata', 3); C.som.achou(); balao(c, 'Leva. É menos peso para eu carregar.'); } },
      { txt: 'Até mais', f: () => {} },
    ].filter(Boolean)));
  }
  function falaPoupado() {
    const v = D().volta || {}, corpo = eu.corpo;
    if (v.deu) return abreFala(poupado.nome, ['Era só isso. Vai pela sombra.']);
    abreFala(poupado.nome, ['Abaixa a mão. Eu não vim brigar.', 'Outro dia eu corri de você, sangrando, e você não veio atrás. Fiquei pensando nisso a noite inteira.', 'Larguei o bando. Toma. Não é muito.'], () => {
      v.deu = 1; const it = [['carneAssada', 2], ['tala', 1], ['trapos', 3]][R() * 3 | 0]; if (guarda(corpo.grade, it[0], it[1])) C.largaChao(it[0], it[1]);
      corpo.cunhas += 6; C.som.achou();
      const r = boato() || ['E não anda de noite perto do acampamento. De madrugada, sim: aí todo mundo dorme.']; abreFala(poupado.nome, r);
    });
  }

  // ---------- o que o resto do jogo pergunta ----------
  const mapa = id => {   // o medalhão do mapa só muda depois que você viu
    const s = L(id) && L(id).sabe; if (!s) return null;
    return { ferrugem: ['gente', 'torre'], moradores: ['gente', 'casa'], fendas: ['trabalho', 'picareta'], vazio: ['trabalho', id === 'tuneis' ? 'arco' : id === 'raspagem' ? 'picareta' : 'caveira'] }[s] || null;
  };
  const extra = loja => loja === 'fendas' && G.donos && L('raspagem').dono === 'fendas' && G.dia - L('raspagem').desde >= 3 ? ['ferro', 'sopa', 'mochLona', 'botas', 'lanca'] : [];   // v55: a água voltou, a loja cresce
  const temBandido = () => !G.donos || ['brasa', 'bando'].includes(L('acampamento').dono);
  function luzes(l, esc) { if (esc > 0.3) for (const n of [civis[3], guardas[0], guardas[2]]) if (!n.oculto && !n.caido) l.push({ x: n.x + 14, y: n.y - 90, r: 280, cor: [255, 200, 110], chama: true }); }
  function fumaca(dt) {   // a coluna de fumaça de um fogo com dono: vê-se antes de ver o fogo
    if (eu.sub) return;
    for (const f of [C.M.fogueira, C.M.donos.fogo]) if (f.fogo !== false && Math.abs(f.x - eu.x) < 1500 && Math.abs(f.y - eu.y) < 1300 && R() < dt * 13)
      G.poeira.push({ x: f.x + entre(-6, 6), y: f.y - 60, vx: entre(8, 22), vy: entre(-95, -70), t: 0, v: entre(4, 6), tam: 4 + (R() * 5 | 0), c: [148, 132, 118] });
  }
  return { podeVir, comeca, dia, passo, pula, fica, sai, caiu, fugiu, escapou, visita, fala, falaGuarda, boato, conte, mapa, extra, temBandido, luzes, fumaca, toma, arruma, peso, escolhe, civis, guardas, poupado, marcado, comparsas, herdeiro, piquete, HERDEIROS, longe };
}
