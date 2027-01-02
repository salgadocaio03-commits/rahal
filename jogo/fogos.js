// Rahal: o fogo e o que se monta em qualquer lugar (26/12/2026, pedido do Caio).
// Fogueiras acesas nas cidades, perto dos comerciantes de cada bioma e nos poços; toda fogueira cozinha, com um menu só. E o menu Construir (B, ou
// segurar Select), que abre em qualquer lugar e diz o que cada coisa pede, o que falta e onde se acha. Não guarda nada no save.
import { PARADAS, pertoDaEstrada } from './terras.js?v=95';

export function criaFogos(C) {
  const { G, eu, M, dist, som, aviso, escolhas, conta, tem } = C, bolsa = () => eu.corpo.grade;

  // ---------- onde há fogo aceso ----------
  let vizinhas = [];
  const noChao = (x, y) => vizinhas.every(c => {
    if (c.chao || c.oculto && c.nome !== 'fogueira' || Math.abs(c.x - x) > 700 || Math.abs(c.y - y) > 600) return true;
    if (c.caixas && c.caixas.some(([a, b, w, h]) => x > c.x + a - 80 && x < c.x + a + w + 80 && y > c.y + b - 60 && y < c.y + b + h + 64)) return false;
    return c.tipo !== 'peca' ? !c.usa || Math.hypot(c.x - x, c.y - y) > 120 : Math.hypot(c.x - x, (c.y - y) * 1.3) > (c.raio || 20) + 84;
  });
  const longe = (c, x, y) => Math.abs(c.x - x) > 1500 || Math.abs(c.y - y) > 1400;
  function acha(x, y, perto) {   // o canto livre mais perto, fora da estrada e do pé das casas
    for (let d = perto; d < 620; d += 50) for (let k = 0; k < 14; k++) { const a = 1.9 + (k % 2 ? -1 : 1) * Math.ceil(k / 2) * 0.45, u = Math.round(x + Math.cos(a) * d), v = Math.round(y + Math.sin(a) * d * 0.8); if (!pertoDaEstrada(u, v, 70) && !C.barra(u, v) && noChao(u, v) && C.gente().every(p => p.sub || Math.hypot((p.casa || p).x - u, (p.casa || p).y - v) > 80)) return [u, v]; }
    return null;
  }
  const CANTO = { debaixo: [-95, 100] };   // rua cheia, sem canto livre nas contas: o lugar foi escolhido à mão
  const novos = [];
  function semeia() {
    for (const c of M.coisas) if (c.nome === 'fogueira' && c.fogo && !M.fogos.includes(c)) M.fogos.push(c);   // a do Posto da Guilda
    const L = C.LUGAR, l = [...['onibus', 'cisterna', 'ferrugem', 'oasis', 'estacao', 'cidade', 'forte', 'porto', 'mosteiro', 'vilapedra', 'debaixo'].filter(k => L[k]).map(k => [L[k].x, L[k].y, 230, k]),
      ...C.lojistas().map(c => [c.x, c.y, 170, c.nome]), ...PARADAS.map(([x, y], i) => [x + (i % 2 ? 60 : -60), y - 150, 90, 'poço'])];
    const tudo = M.coisas.concat(M.terras.todas);
    for (const [x, y, d, nome] of l) {
      if (M.fogos.some(f => Math.hypot(f.x - x, f.y - y) < 640)) continue; vizinhas = tudo.filter(c => !longe(c, x, y)); const q = CANTO[nome] ? [x + CANTO[nome][0], y + CANTO[nome][1]] : acha(x, y, d); if (!q) continue;
      const f = C.peca(q[0], q[1]); Object.assign(f, { fogo: true, r: 260, deQuem: nome }); M.coisas.push(f); M.fogos.push(f); novos.push(f);
    }
  }
  function arruma() { for (const f of novos) { f.oculto = C.obras().some(p => Math.hypot(p.x - f.x, p.y - f.y) < 190); f.fogo = !f.oculto; } }   // quem construiu a base em cima do lugar fica com o lugar
  const acesos = () => [...M.fogos.filter(f => f && f.fogo !== false && !f.oculto), ...C.deViagem()];

  // ---------- mexer no fogo: um menu só ----------
  const interativos = () => acesos().filter(f => Math.abs(f.x - eu.x) < 160 && Math.abs(f.y - eu.y) < 160 && (C.temCru() || (!f.usa || f.usa === 'lenhaFogo') && !(C.podeSentar(f) && !f.feita))).map(f => ({ x: f.x, y: f.y, usa: 'fogueira', alcance: 100, ref: f }));
  function menu(c) {
    const f = c.ref || c, cru = C.temCru(), assa = () => C.assa(c), sopa = C.ensopado(), senta = C.podeSentar(f), minha = f.feita;
    if (cru && !sopa && !senta) return assa();
    escolhas('O fogo', [sopa && { txt: 'Fazer um ensopado', f: sopa }, { txt: sopa ? 'Só assar' : 'Assar a carne', off: !cru, info: cru ? '' : 'nada cru na mochila', porque: 'Carne de bicho, calango e peixe assam aqui. Você não tem nada cru.', f: assa },
      senta && { txt: 'Sentar perto do fogo', f: () => C.senta(f) }, minha && { txt: 'Pôr mais lenha', off: !conta(bolsa(), 'lenha'), info: conta(bolsa(), 'lenha') ? '' : 'falta lenha', porque: 'Falta lenha.', f: () => C.lenha(f) }, { txt: 'Deixar', f: () => {} }].filter(Boolean));
  }

  // ---------- o menu Construir ----------
  const LOJA = 'em loja de utilidades', ONDE = { flecha: 'flechas, em quase toda loja', oleo: 'óleo, no Armazém da Guilda', lenha: 'lenha, nos arbustos secos', pederneira: 'pederneira, ' + LOJA, martelo: 'martelo, ' + LOJA, trapos: 'trapo, em quase toda loja', tendaLevar: 'tenda de levar, ' + LOJA, ossoLongo: 'osso comprido, na areia, onde bicho grande morreu', couro: 'couro, de hiena', kitReparo: 'kit de reparo, no Armazém da Guilda', sucata: 'sucata, nos montes de ferro velho' };
  const NOME = { flecha: ['flecha', 'flechas'], oleo: ['lata de óleo', ''], lenha: ['lenha', 'lenhas'], pederneira: ['pederneira', ''], martelo: ['martelo', ''], trapos: ['trapo', 'trapos'], tendaLevar: ['tenda de levar', ''], ossoLongo: ['osso comprido', ''], couro: ['couro', 'couros'], lanca: ['lança', ''], kitReparo: ['kit de reparo', ''], sucata: ['sucata', 'sucatas'], bracoCasco: ['braço de Casco', ''], pernaCasco: ['perna de Casco', ''] };
  const falta = pede => Object.entries(pede).filter(([id, n]) => conta(bolsa(), id) < n && !(n === 1 && tem(eu.corpo, id)));
  const diz = l => l.map(([id, n]) => { const q = n - conta(bolsa(), id); return (q > 1 ? q + ' ' : '') + NOME[id][q > 1 ? 1 : 0]; }).join(', ').replace(/, ([^,]*)$/, ' e $1');
  const f2 = t => (/\d|, | e /.test(t) ? 'faltam ' : 'falta ') + t;
  const RECEITAS = [
    { nome: 'Fogueira', icone: 'lenha', pede: { lenha: 3, pederneira: 1 }, desc: 'Esquenta, clareia e assa carne. O fogo come três lenhas; a pederneira fica com você.', f: () => C.monta() },
    { nome: 'Tenda', icone: 'tendaLevar', pede: { tendaLevar: 1 }, desc: 'Sombra de dia e cama de noite. Depois você enrola e leva.', f: () => C.arma() },
    { nome: 'Estaca da base', icone: 'martelo', pede: { martelo: 1, lenha: 2, trapos: 1 }, desc: 'O chão em volta vira seu: ali dá para erguer casa, baú, forno, poço, muro e gaiola.', f: () => C.martelo() },
    { nome: 'Flechas de fogo', icone: 'flechaFogo', pede: { flecha: 5, trapos: 1, oleo: 1 }, pronto: 'pronto para fazer', desc: 'Trapo com óleo na ponta de cinco flechas. Quem leva uma pega fogo.', f: () => C.flechaFogo() },
  ];
  const linha = r => { const l = falta(r.pede), onde = l.map(([id]) => ONDE[id]).filter(Boolean).join('; '), trava = r.trava ? r.trava() : '';
    return { txt: r.nome, icone: r.icone, info: l.length ? f2(diz(l)) : trava || r.pronto || 'pronto para montar', off: l.length > 0 || !!trava, porque: onde ? 'Onde achar: ' + onde + '.' : trava && trava[0].toUpperCase() + trava.slice(1) + '.', desc: r.desc + (onde ? ' Onde achar: ' + onde + '.' : ''), f: r.f }; };
  function construir() {
    if (eu.caido || G.evento) return;
    const corpo = C.membros().map(linha), fecha = { txt: 'Fechar', desc: ' ', f: () => {} };   // muleta, perna de pau: até debaixo da terra
    if (eu.sub && corpo.length) return escolhas('Construir', [...corpo, fecha]);
    if (eu.sub) { som.nao(); return aviso('Aqui dentro não dá para montar nada.', 2); }
    escolhas('Construir', [...corpo, ...(C.podeBase() ? [{ txt: 'Obras do seu terreno', icone: 'martelo', info: '', desc: 'Tudo o que se ergue em volta da sua estaca.', f: () => C.base() }] : []), ...RECEITAS.filter(r => !(C.podeBase() && r.nome === 'Estaca da base')).map(linha), { txt: 'Como construir cada coisa', icone: 'martelo', info: 'o que pede e onde achar', desc: 'Tudo o que dá para fazer: o que pede, onde se acha e o passo a passo.', f: () => C.guia() }, fecha]);
  }
  const serve = id => [...RECEITAS, ...C.membros()].filter(r => id in r.pede).map(r => { const l = falta(r.pede); return `<b>${r.nome}</b>: ${l.length ? f2(diz(l)) : 'dá para montar'}`; });   // a linha da mochila
  return { arruma, semeia, novos, acesos, interativos, menu, construir, serve, RECEITAS, soltos: () => [...C.membros(), ...RECEITAS] };
}
