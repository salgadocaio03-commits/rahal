// Rahal: a têmpera (02/01/2027, plano em docs/design/2027-01-01-itens-raros-e-tempera.md).
// Arma quente se esfria num banho, e o que está no banho entra no ferro: a pessoa escolhe o efeito, em vez do sorteio.
// Uma por arma (outra apaga a anterior); as lendárias ficam de fora. O efeito mora em it.ef, como o das armas achadas, então o save já o guarda.
// Estado em G.temp = { viu: { banho: 1 } }: os banhos que um ferreiro já explicou (são os que aparecem em Como construir).
// BANHO NOVO: uma linha em BANHOS, o efeito em EFEITOS (itens.js), o que ele faz em acertou() ou forca(), e o material em guia.js (ACHA).
import { ITENS, EFEITOS, nomeIt } from './itens.js?v=95';

export const BANHOS = {
  furia: { nome: 'Banho do ovo', pede: { ovoMae: 1 }, cunhas: 180, quem: ['bento'],
    diz: ['O Bento dá dois passos para trás. "Isso é da Mãe. Você é doido, ou é burro?"', '"...Traz aqui. Fecha a porta. Meu avô contava de uma lâmina esfriada num ovo desses. Ela bate com mais raiva quando o dono está mal."'] },
  fogo: { nome: 'Banho de enxofre', pede: { enxofre: 3, oleo: 1 }, cunhas: 80, quem: ['bento', 'tenaz'], nivel: 2, diz: ['"Enxofre. Guarda isso antes que um soldado veja."', '"Com óleo, no banho, ele entra no ferro e não sai mais. Encostou, queima."'] },
  gelo: { nome: 'Banho de lodo', pede: { lodoAzul: 4 }, cunhas: 80, quem: ['tenaz'], nivel: 2, diz: ['"Que lama é essa? ...Minha mão dormiu."', '"Ferro quente nisso fica frio para sempre. Quem apanha dele anda devagar."'] },
  raio: { nome: 'Banho de vidro', pede: { vidroRaio: 2 }, cunhas: 120, quem: ['bento', 'tenaz'], nivel: 2, diz: ['"Vidro de raio. Ouve só: ele ainda zumbe."', '"Moído no banho, o raio muda de casa. Não levanta essa arma em dia de tempestade. Ou levanta."'] },
  sangue: { nome: 'Banho de sal rosa', pede: { salRosa: 4 }, cunhas: 60, quem: ['bento', 'tenaz'], nivel: 2, diz: ['"Sal rosa? O povo da Arca põe isso na comida."', '"No banho, ele abre uns dentinhos no fio, que ninguém vê. O corte não fecha."'] },
  veneno: { nome: 'Banho da flor', pede: { florNoite: 4 }, cunhas: 60, quem: ['tenaz'], nivel: 2, diz: ['"Flor do Verde. Não põe a mão na boca depois."', '"Fervida, ela vira outra coisa. O fio bebe, e quem encontra o fio bebe também."'] },
  mare: { nome: 'Banho de madrepérola', pede: { madreperola: 5 }, cunhas: 140, quem: ['tenaz'], nivel: 3, diz: ['"Concha. Do mar que ninguém viu."', '"Dizem que a onda vai e devolve. Com ela no ferro, o golpe que acerta devolve um pouco do seu ar."'] },
  canto: { nome: 'Banho da areia', pede: { areiaCanta: 2 }, cunhas: 160, quem: ['tenaz'], nivel: 3, diz: ['"Fala alto, que desse ouvido eu não... espera. Isso eu ouvi."', '"Areia que canta dentro do ferro. Bate com força e quem estiver em volta perde o chão."'] },
  voo: { nome: 'Banho de plumas', pede: { pluma: 8 }, cunhas: 120, quem: ['tenaz'], nivel: 3, leve: true, diz: ['"Pluma não é coisa de forja. Mas eu já fiz pior."', '"Queimada no óleo e passada na faca, ou na corda de um arco. Ela chega sem avisar, e quem leva não sabe de onde veio."'] },
};
// singular e plural do que vai no banho
export const NOMES_BANHO = { ovoMae: ['ovo da Mãe', 'ovos da Mãe'], enxofre: ['enxofre', 'enxofres'], lodoAzul: ['lodo-azul', 'lodos-azuis'], vidroRaio: ['vidro de raio', 'vidros de raio'], salRosa: ['sal rosa', 'sais rosa'], florNoite: ['flor-da-noite', 'flores-da-noite'], madreperola: ['madrepérola', 'madrepérolas'], areiaCanta: ['areia que canta', 'frascos de areia que canta'], pluma: ['pluma', 'plumas'] };
const LANCA = new Set(['funda', 'boleadeira', 'zarabatana']), FACAS = new Set(['faca', 'facasGemeas', 'cintoFacas']);
// esta arma aceita este banho? Devolve o motivo quando não ('' = aceita)
export function recusa(it, k) {
  if (!it || !ITENS[it.id] || ITENS[it.id].tipo !== 'arma') return 'Você não tem arma na mão.';
  const d = ITENS[it.id]; if (it.lend) return 'Essa já tem dono por dentro. Não aceita outro banho.';
  if (d.ferramenta || LANCA.has(it.id)) return 'Isso não é ferro de forja.';
  if (it.ef === k) return 'Ela já tem esse banho.';
  const leve = d.classe === 'arco' || FACAS.has(it.id);
  if (BANHOS[k].leve && !leve) return 'Pluma só serve em faca e em arco.';
  if (!BANHOS[k].leve && d.classe === 'arco') return 'Arco não vai ao fogo. Traz uma arma de ferro.';
  return '';
}

export function criaTempera(C) {
  const { G, eu, som, aviso, abreFala, escolhas, R, dist } = C, lista = l => l.length < 2 ? l.join('') : l.slice(0, -1).join(', ') + ' e ' + l.at(-1);
  const bolsa = { tenho: id => C.conta(eu.corpo.grade, id), gasta: p => { for (const id in p) C.tira(eu.corpo.grade, id, p[id]); } }, mao = () => eu.corpo.eq.arma1;
  const comeca = d => { G.temp = { viu: { ...(d && d.viu || {}) } }; }, viu = k => !!(G.temp && G.temp.viu[k]);
  const principal = k => Object.keys(BANHOS[k].pede)[0], diz = p => lista(Object.entries(p).map(([id, n]) => C.diz(id, n)));
  const dele = (quem, F = bolsa) => Object.keys(BANHOS).filter(k => BANHOS[k].quem.includes(quem) && (F.tenho(principal(k)) > 0 || viu(k)));

  function faz(k, F, cunhas, seu, volta) {
    const it = mao(), B = BANHOS[k]; if (recusa(it, k)) return;
    F.gasta(B.pede); eu.corpo.cunhas -= cunhas; if (cunhas) som.moeda(); it.ef = k; it.gasto = 0; G.temp.viu[k] = 1;
    C.passaTempo(180); som.forja(); G.flash = Math.max(G.flash || 0, 0.25); if (seu) C.aprende('forja', 1); C.lembra('Uma arma minha passou por um banho de forja: ' + nomeIt(it).toLowerCase() + '.');
    aviso((seu ? 'O ferro grita, e o vapor sobe com outra cor. ' : 'O ferro entra no banho e grita. ') + 'Agora é ' + nomeIt(it).toLowerCase() + '.', 4); if (volta) setTimeout(() => { if (!G.fala && !G.menu) volta(); }, 90);
  }
  function banhos(titulo, l, F, seu, volta) {
    const it = mao();
    escolhas(titulo, [...l.map(k => {
      const B = BANHOS[k], cunhas = seu ? 0 : B.cunhas, falta = Object.entries(B.pede).filter(([id, n]) => F.tenho(id) < n), nao = recusa(it, k);
      const faco = () => faz(k, F, cunhas, seu, volta);
      return { txt: B.nome, icone: principal(k), info: diz(B.pede) + (cunhas ? ', ' + cunhas + ' cunhas' : ''), off: !!nao || falta.length > 0 || eu.corpo.cunhas < cunhas,
        desc: EFEITOS[k].nome + ': ' + EFEITOS[k].desc[0].toLowerCase() + EFEITOS[k].desc.slice(1) + (it && it.ef && !it.lend ? ' A arma perde o que já tem.' : ''),
        porque: nao || (falta.length ? (falta.length > 1 || falta[0][1] - F.tenho(falta[0][0]) > 1 ? 'Faltam ' : 'Falta ') + lista(falta.map(([id, n]) => C.diz(id, n - F.tenho(id)))) + '.' : 'Faltam cunhas.'),
        f: () => (it.ef ? escolhas('Uma arma só guarda um banho', [{ txt: 'Apagar ' + EFEITOS[it.ef].nome.toLowerCase() + ' e fazer este', f: faco }, { txt: 'Deixar como está', f: () => volta && volta() }]) : faco()) };
    }), { txt: 'Agora não', desc: ' ', f: () => volta && volta() }]);
  }
  // no ferreiro: a linha só aparece com a coisa certa na mochila (ou se ele já explicou)
  function opcao(quem, nome, volta) {
    const l = dele(quem); if (!l.length) return null;
    return { txt: 'Temperar a arma da mão', info: mao() ? nomeIt(mao()).toLowerCase() : 'nenhuma', f: () => { const novo = l.find(k => !viu(k)); if (!novo) return banhos(nome, l, bolsa, false, volta); for (const k of l) if (bolsa.tenho(principal(k))) G.temp.viu[k] = 1; abreFala(nome, BANHOS[novo].diz, () => banhos(nome, l, bolsa, false, volta)); } };
  }
  // ele repara no que você traz, antes de você dizer qualquer coisa
  const repara = quem => (dele(quem).some(k => !viu(k)) ? (quem === 'bento' ? [bolsa.tenho('ovoMae') && !viu('furia') ? 'Que cheiro é esse na sua mochila? ...Não. Não me diga que é o que eu estou pensando.' : 'Espera. Isso aí na sua mochila... deixa eu ver.'] : ['O que você traz aí não é só ferro. Deixa eu ver.']) : null);
  // na sua oficina: sem cunhas, com o material dos baús, e só quem aprendeu. O ovo, não: isso é com o Bento
  function naOficina(F, volta) {
    const l = Object.keys(BANHOS).filter(k => BANHOS[k].nivel && C.sabe('forja', BANHOS[k].nivel) && (F.tenho(principal(k)) > 0 || viu(k))); if (!l.length) return [];
    return [{ txt: 'Temperar a arma da mão', info: mao() ? nomeIt(mao()).toLowerCase() : 'nenhuma', f: () => banhos('A tina da oficina', l, F, true, volta) }];
  }

  // ---------- na luta ----------
  // Fúria da Mãe: quanto mais ferido está quem bate, mais forte
  const forca = (at, ar) => (ar.ef === 'furia' && at ? 1 + 0.36 * (1 - Math.max(0, Math.min(1, at.vida))) : 1);
  function acertou(at, o, ar, forte) {
    if (!at || !ar.ef) return;
    if (ar.ef === 'mare') at.fol = Math.min(1, (at.fol || 0) + (ar.fol || 0.1) * (forte ? 0.7 : 0.45));
    else if (ar.ef === 'canto' && forte && G.t > (at.cantou || 0)) {
      at.cantou = G.t + 5; C.anel(o.x, o.y - 30, EFEITOS.canto.cor, 190, 0.5); som.em(o.x).canto();
      for (const q of C.contra(at)) if (q !== o && !q.caido && !q.oculto && !q.arena && dist(q, o) < 190) { q.equil -= 0.3; if (!q.chefe && !C.grande(q)) { q.estado = 'atordoado'; q.bloqueando = false; q.acao = { t: 0, dur: 0.6 }; } }
    }
  }
  // Silêncio do voo: quem leva sem ter te visto não sabe de onde veio. Procura, e demora a chamar os outros
  function calou(o, at, ar) {
    if (ar.ef !== 'voo' || at !== eu || o.calado > G.t) return false;
    o.calado = G.t + 8; o.dorme = false; o.alvo = { x: o.x + (R() - 0.5) * 320, y: o.y + (R() - 0.5) * 220 }; o.espera = 5; return true;
  }
  // ---------- o brilho no ferro ----------
  const PINTA = new Map();
  function brilha(g, NQ, chave, ef, x, y) {
    const cor = EFEITOS[ef] && EFEITOS[ef].cor; if (!NQ || !cor) return; const k = chave + ef; let c = PINTA.get(k);
    if (!c) {
      const [sx, sy, w, h] = NQ.r; c = document.createElement('canvas'); c.width = w; c.height = h; const q = c.getContext('2d', { willReadFrequently: true }); q.drawImage(NQ.img, sx, sy, w, h, 0, 0, w, h); const D = q.getImageData(0, 0, w, h), d = D.data, v = [1, 3, 5].map(i => parseInt(cor.slice(i, i + 2), 16));
      for (let i = 0; i < d.length; i += 4) {   // só o metal (cinza) e, em arma sem metal claro, as luzes dela
        if (d[i + 3] < 90) { d[i + 3] = 0; continue; } const mx = Math.max(d[i], d[i + 1], d[i + 2]), mn = Math.min(d[i], d[i + 1], d[i + 2]), luz = mx / 255, metal = mx - mn < 46;
        d[i + 3] = metal && luz > 0.3 ? 110 + 130 * luz : luz > 0.62 ? 90 : 0; for (let j = 0; j < 3; j++) d[i + j] = Math.min(255, v[j] * (0.45 + 0.75 * luz));
      }
      q.putImageData(D, 0, 0); PINTA.set(k, c); if (PINTA.size > 300) PINTA.delete(PINTA.keys().next().value);
    }
    const a = g.globalAlpha; g.globalAlpha = a * (0.62 + 0.2 * Math.sin(G.t * 2.4)); g.drawImage(c, x + NQ.dx, y + NQ.dy, NQ.w, NQ.h); g.globalAlpha = a;
  }
  // em Como construir, só os que um ferreiro já explicou
  const guia = () => Object.keys(BANHOS).filter(viu).map(k => { const B = BANHOS[k], seu = B.nivel && C.sabe('forja', B.nivel); return { nome: B.nome, icone: principal(k), pede: B.pede, tempera: true, desc: EFEITOS[k].nome + '. ' + EFEITOS[k].desc + ' Uma arma guarda um banho só.', f: () => {},
    passos: [B.leve ? 'Ponha na mão a faca ou o arco.' : 'Ponha na mão a arma de ferro que vai ao banho. Lendária não aceita.', 'Leve tudo ' + lista(B.quem.map(q => (q === 'bento' ? 'ao Ferreiro Bento, no Ponto Final' : 'ao Tenaz, na Forja dos Trilhos'))).replace(' e ao', ', ou ao') + ', com ' + B.cunhas + ' cunhas.', seu ? 'Ou faça você, de graça, na oficina da sua base.' : ''] }; });
  return { comeca, dados: () => G.temp, opcao, repara, naOficina, forca, acertou, calou, brilha, guia, viu };
}
