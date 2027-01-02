// Rahal: o dinheiro (v57). O que se faz com as cunhas além de comprar: guardar no cofre da Guilda, pôr numa
// caravana, alugar banca no Ponto Final, pagar por um boato que presta, pedir emprestado à Lua e mandar remendar a roupa.
// Também mora aqui o caixa das lojas, que é contado e volta aos poucos.
// Nada disto é tarefa: não tem aviso, marca no mapa nem lista. O jogo passa o que este arquivo precisa por C (contexto).
import { ITENS, LUGAR_DA_LOJA, fatorDe, precoIt, conta, guarda, guardaIt, novaGrade } from './itens.js?v=94';

// quanto cada vendedor junta para comprar o que você traz; por dia volta um terço disso
export const CAIXA = { cumbuca: 150, olinda: 90, maresia: 240, vidro: 180, feira: 260, zuleica: 110, celeste: 70, tonha: 90, bento: 320, lauro: 220, iris: 240, lua: 380, joana: 70, ferrugem: 460, guilda: 420, fendas: 180, jandira: 170, firma: 80, mosteiro: 90, zinco: 280, quartel: 520, tenaz: 260, nilza: 60, parafuso: 200, perolino: 950, alva: 120, marola: 260, seiva: 140, remanso: 90, serra: 420, zaira: 210 };
// quanto rende a mais cada caravana quando chega ao fim da estrada (a do sal é a mais assaltada)
const RENDE = { oeste: 0.15, sal: 0.3, sul: 0.2 };
const BANCA = { preco: 35, dias: 5, paga: 0.7, porDia: 90, cada: 6 }, TAXA_COFRE = 0.05, PRAZO = 6, JURO = 1.3;

export function criaDinheiro(C) {
  const { G, eu, dist, som, aviso, balao, abreFala, escolhas, extenso, R } = C;
  const D = () => G.din, bolso = () => eu.corpo.cunhas, FALTA = 'Faltam cunhas.';
  const paga = n => { eu.corpo.cunhas -= n; som.moeda(); }, recebe = n => { eu.corpo.cunhas += n; som.moeda(); };
  const cunhas = n => extenso(n) + (n === 1 ? ' cunha' : ' cunhas');

  const novo = () => ({ caixa: {}, cofre: 0, aposta: {}, prontas: 0, divida: null, banca: null });
  function comeca(d) {
    G.din = d ? { ...novo(), ...JSON.parse(JSON.stringify(d)) } : novo();
    if (D().banca) D().banca.grade = d && d.banca ? C.desGrade(d.banca.grade) : novaGrade(6, 5);
    visita = null;
  }
  const dados = () => { anota(); const d = D(); return { ...d, banca: d.banca ? { ...d.banca, grade: C.serGrade(d.banca.grade) } : null }; };

  // ---------- o caixa das lojas ----------
  const anota = () => { for (const k in CAIXA) if (G.lojas[k]) D().caixa[k] = G.lojas[k].cunhas; };
  const caixa = (k, antes) => (k in CAIXA ? D().caixa[k] ?? CAIXA[k] : antes);
  const caravana = lojas => { for (const k of lojas) if (k in CAIXA && G.lojas[k]) G.lojas[k].cunhas = Math.min(Math.round(CAIXA[k] * 1.5), G.lojas[k].cunhas + Math.round(CAIXA[k] * 0.4)); };

  // ---------- o amanhecer ----------
  function dia() {
    anota();
    for (const k in CAIXA) { const n = D().caixa[k] ?? CAIXA[k]; D().caixa[k] = n < CAIXA[k] ? Math.min(CAIXA[k], n + Math.ceil(CAIXA[k] / 3)) : Math.round(n - (n - CAIXA[k]) * 0.5); }
    vendeBanca();
    const V = D().divida; if (V && G.dia > V.ate) V.deve = Math.ceil(V.deve * 1.08);   // atrasou: cresce
  }

  // ---------- a Odete: o cofre e as caravanas ----------
  function menuCofre(volta, quem = 'Odete') {
    const d = D(), b = bolso(), metade = Math.floor(b / 2), poe = n => { const corte = C.semTaxa() ? 0 : Math.max(1, Math.round(n * TAXA_COFRE)); paga(n); d.cofre += n - corte; aviso(quem === 'Odete' ? 'A Odete tranca o cofre e risca o livro.' : 'O selo da Guilda estala no papel. A conta é a mesma em todo lugar.', 2.5); menuCofre(volta, quem); };
    const tira = n => { d.cofre -= n; recebe(n); menuCofre(volta, quem); };
    escolhas('Cofre da Guilda', [
      b >= 20 && { txt: 'Guardar tudo (' + b + ' cunhas)', f: () => poe(b) },
      metade >= 20 && { txt: 'Guardar metade (' + metade + ' cunhas)', f: () => poe(metade) },
      d.cofre > 0 && { txt: 'Tirar tudo (' + d.cofre + ' cunhas)', f: () => tira(d.cofre) },
      d.cofre >= 40 && { txt: 'Tirar metade (' + Math.floor(d.cofre / 2) + ' cunhas)', f: () => tira(Math.floor(d.cofre / 2)) },
      { txt: 'Voltar', f: volta },
    ].filter(Boolean), d.cofre ? 'Guardado: ' + d.cofre + ' cunhas.' : C.semTaxa() ? 'Para quem é da casa, a Guilda não cobra.' : 'De cada vinte cunhas, uma fica com a Guilda.');
  }
  function menuAposta(volta) {
    const quem = C.caravanas();   // [{ id, nome, perdida }]
    const quanto = c => escolhas(c.nome, [...[40, 120, 300].map(n => ({ txt: 'Pôr ' + n + ' cunhas', off: bolso() < n, porque: FALTA, f: () => {
      paga(n); D().aposta[c.id] = { q: n, t: C.agoraMin() };
      abreFala('Odete', ['Anotado: ' + cunhas(n) + ' na carga de ' + c.nome + '.', 'Chegou, você recebe a sua parte. Não chegou, ninguém recebe. Nem eu.'], volta);
    } })), { txt: 'Voltar', f: () => menuAposta(volta) }], { oeste: 'Estrada curta e batida. Rende pouco.', sal: 'Atravessa o sal. Rende bem, quando chega.', sul: 'Estrada do meio. Nem muito, nem pouco.' }[c.id]);
    escolhas('Pôr cunhas numa caravana', [
      ...quem.map(c => ({ txt: c.nome + (D().aposta[c.id] ? ' (já tem cunha sua)' : ''), off: !!D().aposta[c.id] || c.perdida, porque: c.perdida ? 'Essa não voltou ainda.' : 'Uma por vez.', f: () => quanto(c) })),
      { txt: 'Voltar', f: volta }]);
  }
  const opcoesOdete = volta => [
    D().prontas > 0 && { txt: 'Receber a sua parte da caravana (' + D().prontas + ' cunhas)', f: () => { const n = D().prontas; D().prontas = 0; recebe(n); abreFala('Odete', ['Chegou inteira. Toda a sua parte está aqui, pode contar.'], volta); } },
    D().perdeu && { txt: 'Perguntar da caravana', f: () => { D().perdeu = 0; abreFala('Odete', ['Não chegou. O que você pôs foi junto.', 'Eu também perdi. A estrada não devolve.'], volta); } },
    { txt: 'Pôr cunhas numa caravana', f: () => menuAposta(volta) },
    { txt: 'Cofre da Guilda', f: () => menuCofre(volta) },
  ];
  function chegou(id) { const a = D().aposta[id]; if (!a || C.agoraMin() - a.t < 500) return; D().prontas += Math.round(a.q * (1 + RENDE[id])); delete D().aposta[id]; }
  function perdeu(id) { if (!D().aposta[id]) return; delete D().aposta[id]; D().perdeu = 1; }

  // ---------- a banca na rua do Ponto Final (com o Seu Lauro) ----------
  const naBanca = () => D().banca && G.dia < D().banca.ate;
  function vendeBanca() {   // o sobrinho do Lauro vende um pouco por dia, a preço de rua
    const B = D().banca; if (!B || G.dia > B.ate) return;
    let sobra = BANCA.porDia; const merc = G.mercado.pontofinal || (G.mercado.pontofinal = {}), hoje = {};   // a rua é a mesma das lojas: muito da mesma coisa, e o preço cai
    for (const e of B.grade.l.slice().sort(() => R() - 0.5)) {
      const it = e.it, um = Math.max(1, Math.floor(precoIt(it) * fatorDe('lauro', it.id) * BANCA.paga * (['arma', 'roupa', 'mochila'].includes(ITENS[it.id].tipo) ? 0.5 : 1) * (1 - 0.5 * (it.gasto || 0)) * (1 - 0.5 * (merc[it.id] || 0))));
      if (!ITENS[it.id].val || ITENS[it.id].tipo === 'dinheiro') continue;
      if (ITENS[it.id].ilegal) { if (R() < 0.4) { B.grade.l.splice(B.grade.l.indexOf(e), 1); B.levou = 1; } continue; }
      let n = 0; while (n < it.q && (hoje[it.id] || 0) < BANCA.cada && um <= sobra && (it.q > 1 ? R() < 0.75 : R() < 0.45)) { n++; hoje[it.id] = (hoje[it.id] || 0) + 1; merc[it.id] = Math.min(1, (merc[it.id] || 0) + 0.03 + (ITENS[it.id].val || 0) / 800); sobra -= um; B.gaveta += um; }
      it.q -= n; if (it.q <= 0) B.grade.l.splice(B.grade.l.indexOf(e), 1);
    }
  }
  const opcoesLauro = volta => {
    const B = D().banca, aluga = () => { paga(BANCA.preco); D().banca = { grade: B ? B.grade : novaGrade(6, 5), gaveta: B ? B.gaveta : 0, ate: Math.max(G.dia, naBanca() ? B.ate : 0) + BANCA.dias };
      abreFala('Seu Lauro', ['Uma tábua, um pano e o meu sobrinho gritando. É a melhor banca da rua.', 'Põe o que quiser vender. Ele vende um pouco por dia, a preço de rua, que é melhor que o meu.'], volta); };
    return [
      B && B.gaveta > 0 && { txt: 'Receber da banca (' + B.gaveta + ' cunhas)', f: () => { const n = B.gaveta; B.gaveta = 0; recebe(n); const l = B.levou; B.levou = 0; abreFala('Seu Lauro', [l ? 'Está tudo aí. Menos o que o Cobrador levou. Não me põe erva na banca, criatura.' : 'Está tudo aí. O menino tirou só a merenda dele.'], volta); } },
      B && (naBanca() || B.grade.l.length > 0) && { txt: naBanca() ? 'Arrumar a banca' : 'Tirar as coisas da banca', f: () => C.abreGrade('Banca na rua', B.grade) },
      { txt: (naBanca() ? 'Pagar mais cinco dias da banca (' : 'Alugar uma banca por cinco dias (') + BANCA.preco + ' cunhas)', off: bolso() < BANCA.preco, porque: FALTA, f: aluga },
    ];
  };

  // ---------- a Tonha: o boato que presta ----------
  const PRECO_BOATO = 15;
  const opcaoBoato = volta => ({ txt: 'Pagar por um boato que presta (' + PRECO_BOATO + ' cunhas)', off: bolso() < PRECO_BOATO, porque: FALTA, f: () => {
    const l = C.boatoBom(); if (!l) { abreFala('Tonha', ['Guarda a sua cunha. O que eu sei, você já sabe.'], volta); return; }
    paga(PRECO_BOATO); l.faz(); abreFala('Tonha', l.fala, volta);
  } });

  // ---------- a Lua empresta ----------
  const opcoesLua = volta => {
    const V = D().divida;
    if (V) return [
      { txt: 'Pagar a dívida (' + V.deve + ' cunhas)', off: bolso() < V.deve, porque: FALTA, f: () => { paga(V.deve); quita(); abreFala('Lua', ['Certinho. Gosto de gente assim, é rara.', 'Precisando de novo, a mesa é a mesma.'], volta); } },
      bolso() >= 20 && bolso() < V.deve && { txt: 'Pagar uma parte (' + bolso() + ' cunhas)', f: () => { const n = bolso(); paga(n); V.deve -= n; V.ate = Math.max(V.ate, G.dia + 1); abreFala('Lua', ['É um começo. Faltam ' + cunhas(V.deve) + '.'], volta); } },
    ];
    return [{ txt: 'Pedir emprestado', f: () => abreFala('Lua', ['Empresto. Em ' + extenso(PRAZO) + ' dias você me traz de volta, com um pouco mais.', 'Se esquecer, eu mando lembrar.'], () => escolhas('Lua', [
      ...[50, 150, 400].map(n => ({ txt: 'Pegar ' + n + ' e devolver ' + Math.round(n * JURO), f: () => {
        recebe(n); D().divida = { deve: Math.round(n * JURO), ate: G.dia + PRAZO, vez: 0, dia: 0 }; abreFala('Lua', ['Não precisa assinar nada. Eu lembro de rosto.'], volta); } })),
      { txt: 'Deixar para lá', f: volta }])) }];
  };
  const quita = () => { if (D().divida) C.fato('quitou'); D().divida = null; if (visita) embora(); };

  // ---------- a visita de quem cobra ----------
  // Venceu e você está longe das casas: primeiro vem um, para lembrar. Depois vêm três, para levar.
  let visita = null, rel = 0;
  const quemCobra = () => C.cobradores();
  function embora() { for (const b of visita.l) if (!b.caido && !b.oculto) { b.inimigo = false; b.irritado = false; b.ia = 'ronda'; b.alvoLuta = null; const a = Math.atan2(b.y - eu.y, b.x - eu.x); b.casa = { x: b.x + Math.cos(a) * 2600, y: b.y + Math.sin(a) * 2000 }; b.alvo = { ...b.casa }; b.espera = 99; } visita.vai = 1; }
  function briga() { for (const b of visita.l) if (!b.caido) Object.assign(b, { inimigo: true, irritado: true, ia: 'luta', viu: 1.4, raiva: G.t + 40, casa: { x: b.x, y: b.y } }); visita.briga = 1; som.alerta(); }
  function vem() {
    const V = D().divida, l = quemCobra(); if (!l.length || l.some(b => !b.oculto && !b.caido)) return;
    const p = C.lugarAberto(eu, 900, 1200); if (!p || C.naTela(p)) return;
    const n = V.vez ? 3 : 1; V.dia = G.dia; visita = { l: l.slice(0, n), briga: 0, falou: 0, vai: 0 };
    visita.l.forEach((b, i) => { C.ergue(b, p.x + i * 70, p.y + (i % 2) * 40); b.inimigo = false; b.cobra = true; b.nome = 'Gente da Lua'; });
  }
  function cobra() {
    const V = D().divida, b = visita.l[0], tem = bolso(); visita.falou = 1;
    const lin = V.vez ? ['A Lua cansou de esperar.', 'São ' + cunhas(V.deve) + '. Ou a gente leva o que você tiver.'] : ['Calma, é só recado. A Lua mandou lembrar.', cunhas(V.deve).replace(/^./, m => m.toUpperCase()) + '. O prazo já passou.'];
    abreFala(b.nome, lin, () => escolhas(b.nome, [
      { txt: 'Pagar tudo (' + V.deve + ' cunhas)', off: tem < V.deve, porque: FALTA, f: () => { paga(V.deve); quita(); balao(b, 'Está pago. Boa estrada.', 3, 0); } },
      tem >= 10 && tem < V.deve && { txt: 'Dar o que tem no bolso (' + tem + ' cunhas)', f: () => { paga(tem); V.deve -= tem; V.ate = G.dia + 3; V.vez = 1; balao(b, 'Três dias. Depois a conversa é outra.', 3.5, 0); embora(); } },
      !V.vez && { txt: 'Dizer que vai pagar', f: () => { V.vez = 1; V.ate = G.dia + 2; balao(b, 'Dois dias. Eu não venho sozinho da próxima.', 3.5, 0); embora(); } },
      { txt: 'Encarar', f: () => { V.vez = 1; balao(b, 'Você que escolheu.', 2.5, 0); briga(); } },
    ].filter(Boolean)));
  }
  function levaram() {   // caiu na frente deles: levam o que vale e a conta diminui
    const V = D().divida; if (!V || !visita || !visita.briga) return null;
    const c = Math.min(bolso(), V.deve); eu.corpo.cunhas -= c; V.deve -= c;
    const l = eu.corpo.grade.l.filter(e => ITENS[e.it.id].val > 0 && ITENS[e.it.id].tipo !== 'dinheiro').sort((a, b) => precoIt(b.it) * b.it.q - precoIt(a.it) * a.it.q);
    let n = 0; while (V.deve > 0 && l.length && n < 4) { const e = l.shift(); eu.corpo.grade.l.splice(eu.corpo.grade.l.indexOf(e), 1); V.deve -= Math.ceil(precoIt(e.it) * e.it.q * 0.5); n++; }
    const fim = V.deve <= 0; for (const b of visita.l) { C.sai(b); b.cobra = false; } visita = null;
    if (fim) D().divida = null; else { V.ate = G.dia + 3; V.vez = 1; }
    return fim ? 'A gente da Lua levou o que valia. A dívida está paga.' : 'A gente da Lua levou o que valia. Ainda não deu a conta toda.';
  }
  function passo(dt) {
    if ((rel -= dt) > 0) return; rel = 0.5;
    const V = D().divida;
    if (visita) {
      const v = visita, b = v.l[0], vivos = v.l.filter(o => !o.caido);
      if (!vivos.length) { for (const o of v.l) o.cobra = false; visita = null; if (V) V.ate = G.dia + 3; return; }   // derrubou todos: a Lua demora a mandar outros
      if (v.vai || eu.sub) { if (vivos.every(o => !C.naTela(o) && dist(o, eu) > 700)) { for (const o of vivos) { C.sai(o); o.cobra = false; } visita = null; } return; }
      if (!v.briga && !v.vai && vivos.some(o => o.irritado)) { if (V) V.vez = 1; briga(); }
      if (v.briga || G.evento || eu.caido) return;
      if (dist(b, eu) > 3000) { for (const o of vivos) { C.sai(o); o.cobra = false; } visita = null; return; }
      if (!v.falou && dist(b, eu) < 190 && !G.fala && !G.menu && !C.painel()) return cobra();
      if (!v.falou) vivos.forEach((o, i) => { o.alvo = { x: eu.x + (i ? (i - 1.5) * 150 : 70), y: eu.y + (i ? 70 : 20) }; o.casa = { x: o.x, y: o.y }; o.espera = 9; });
      return;
    }
    if (V && G.dia > V.ate && V.dia !== G.dia && C.podeVir() && R() < 0.05) vem();
  }

  // ---------- a roupa que gasta ----------
  const vale = it => Math.max(2, Math.ceil(precoIt(it) * 0.22 * (it.gasto || 0)));
  function remenda(quem, volta, pulou) {
    if (C.temTinta() && !pulou) return abreFala(quem, ['Isso é azul de duna? De verdade?', 'Eu tinjo uma peça sua com isso. Ou remendo, se for remendo.'], () => escolhas(quem, [{ txt: 'Tingir uma peça de azul', f: () => C.tinge(quem, volta) }, { txt: 'Só remendar', f: () => remenda(quem, volta, true) }]));
    const c = eu.corpo, l = [...Object.values(c.eq), ...c.grade.l.map(e => e.it)].filter(it => it && ITENS[it.id].def && (it.gasto || 0) >= 0.1);
    if (!l.length) { abreFala(quem, ['Essa roupa ainda aguenta. Volta quando a costura abrir.'], volta); return; }
    escolhas(quem, [...l.map(it => ({ txt: 'Remendar ' + ITENS[it.id].nome.toLowerCase() + ' (' + vale(it) + ' cunhas)', off: bolso() < vale(it), porque: FALTA, f: () => { paga(vale(it)); it.gasto = 0; C.passaTempo(20); C.mudouRoupa(); aviso('Ponto miúdo, linha dupla. Inteira de novo.', 2.5); setTimeout(() => { if (!G.fala && !G.menu) remenda(quem, volta); }, 50); } })), { txt: 'Pronto', f: volta }]);
  }
  const deve = n => { D().divida = { deve: Math.round(n * JURO), ate: G.dia + PRAZO, vez: 0, dia: 0 }; };   // fiado (a peça de membros.js)
  return { D, deve, menuCofre, comeca, dados, dia, caixa, caravana, passo, chegou, perdeu, opcoesOdete, opcoesLauro, opcaoBoato, opcoesLua, remenda, levaram, vem, naBanca, visita: () => visita, CAIXA };
}
