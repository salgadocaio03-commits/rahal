// Rahal, mini jogo: as coisas que só as cinco regiões vivas têm (26/12/2026): o que se colhe, se bate, se desmancha e se sopra, mais
// as cinco peças dos procurados. A regra de cada preparo mora em vidas.js; aqui ficam a ficha, o ícone e as lojas novas.
import { ITENS, LENDARIAS, LOJAS, LUGAR_DA_LOJA, PRECO_LUGAR, BIOMA_DE } from './itens.js?v=83';
import { icone, pote, lata, PREPAROS } from './biomas.js?v=83';
const m = (nome, bioma, w, h, kg, val, max, desc, ex = {}) => ({ nome, tipo: 'material', bioma, w, h, kg, val, max, desc, ...ex }), pre = (nome, bioma, val, dura, diz, fim, desc, ex = {}) => ({ nome, tipo: 'preparo', bioma, w: 1, h: 1, kg: 0.2, val, max: 4, dura, diz, fim, desc, ...ex });
Object.assign(ITENS, {
  florNoite: m('Flor-da-noite', 'verde', 1, 1, 0.1, 6, 8, 'Só abre no escuro. De dia é um botão feio que ninguém olha. O Mestre Cumbuca usa em quase tudo.'),
  raizFunda: m('Raiz-funda', 'verde', 1, 2, 0.4, 6, 6, 'Comprida, torta, com gosto de terra molhada. Fincada num toco, volta a ser árvore.'),
  lodoAzul: m('Lodo-azul', 'verde', 1, 1, 0.3, 6, 8, 'Cresce na água parada. Frio na mão, e a mão fica dormente.'),
  balsamo: pre('Bálsamo da Beira', 'verde', 34, 420, 'O bálsamo gruda e esquenta. O corpo começa a fechar sozinho.', 'O bálsamo secou.', 'Flor-da-noite com raiz-funda. Passado na ferida, o corpo vai se fechando aos poucos por uns minutos.', { so: 'carne' }),
  olhoCoruja: pre('Colírio de coruja', 'verde', 38, 600, 'Arde. Depois o escuro fica raso, como água clara.', 'O escuro volta a ser escuro.', 'Flor-da-noite com lodo-azul, coado três vezes. Por um bom tempo, a noite e a caverna ficam menos escuras.', { so: 'carne' }),
  cheiroMato: pre('Cheiro-de-mato', 'verde', 36, 420, 'Você cheira a folha pisada. Bicho nenhum acha graça.', 'O cheiro de mato foi embora.', 'Raiz-funda com lodo-azul. Os bichos demoram muito mais a reparar em você.'),
  caldoRuim: { nome: 'Caldo ruim', tipo: 'comida', bioma: 'verde', w: 1, h: 1, kg: 0.4, val: 1, max: 4, fome: 0.05, sede: 0.1, desc: 'O que sai quando a mistura desanda. O Mestre Cumbuca diz que também é conhecimento.' },
  acoAzul: m('Aço azul', 'cinzas', 1, 2, 1.4, 58, 4, 'Saiu do forno no ponto. Azul no fio, limpo por dentro. O Forte quer, e quem foge do Forte também.'),
  acoFrio: m('Aço da vila', 'cinzas', 1, 2, 1.4, 27, 4, 'Bom, mas não ótimo. Saiu do forno um pouco cedo, ou um pouco tarde.'),
  fioAzul: pre('Limalha azul', 'cinzas', 40, 420, 'A limalha gruda no fio. A lâmina entra onde antes batia.', 'A limalha azul acabou.', 'Raspa de aço azul com banha. Na lâmina, faz o golpe passar melhor pela armadura.'),
  chapaNavio: m('Chapa de navio', 'baia', 2, 2, 5, 34, 2, 'Grossa, com a curva do casco. Ninguém mais sabe fazer uma destas.'),
  embrulho: m('Embrulho do muro', 'baia', 1, 1, 0.8, 38, 4, 'Desceu de balde, no escuro, amarrado com fita branca. Dentro tem sabão, açúcar e uma carta que você não leu.', { contrabando: true }),
  rojao: m('Rojão do Faísco', 'dunas', 1, 2, 0.4, 24, 5, 'Papel, pó e uma promessa. Aceso, sobe, estoura e espanta qualquer bicho.', { usa: 'rojao', revenda: 0.34 }),
  areiaCanta: m('Areia que canta', 'dunas', 1, 1, 0.5, 44, 4, 'Um frasco de areia fina. Virado de lado, ela canta uma nota só. A Alvina só enche nas noites de feira.', { revenda: 0.34 }),
  mascaraLua: { nome: 'Máscara das duas luas', tipo: 'roupa', bioma: 'dunas', slot: 'cabeca', w: 1, h: 1, kg: 0.3, val: 120, max: 1, def: 0.02, desc: 'Metade clara, metade escura. Só se troca, nunca se vende, e só em noite de feira.' },
  lenteRaio: m('Lente de raio', 'tempestade', 1, 1, 0.3, 66, 4, 'Vidro de raio soprado fino. Olhando por ela, longe fica perto e a luz fica quieta. A Arca paga caro.'),
  frascoRaio: pre('Frasco de raio', 'tempestade', 48, 300, 'O vidro estala no cabo. A arma formiga na sua mão.', 'O frasco esvaziou. A arma ficou quieta.', 'A Irmã Vidro prende um resto de raio lá dentro. Encostado na arma, cada pancada pode travar quem apanha.'),
});
PREPAROS.push('balsamo', 'olhoCoruja', 'cheiroMato', 'fioAzul', 'frascoRaio');
Object.assign(LENDARIAS, {
  bisturi: { base: 'faca', nome: 'Bisturi', ajuste: { suga: 0.2 }, desc: 'O corte é tão limpo que não dói em quem corta. Um pouco do que ele tira do outro fica com você.' },
  punho: { base: 'maca', nome: 'Punho do Desmanchador', ajuste: { rompe: 2.6, eq: 0.5 }, desc: 'A mão de um Casco, fechada, presa num cabo. Escudo e braço levantado não seguram.' },
  unha: { base: 'lanca', nome: 'Unha', ajuste: { puxa: 150 }, desc: 'Um gancho de estiva do tamanho de um braço. Quem apanha vem junto.' },
  calada: { base: 'sabre', nome: 'Calada', ajuste: { mudo: true }, desc: 'O Falso Guia forrou a lâmina com o couro de um bicho que ninguém reconhece. Ela não faz barulho nenhum. Nem quando acerta.' },
  trovao: { base: 'maca', nome: 'Trovão', ef: 'raio', ajuste: { salta: 230 }, desc: 'Vidro de raio num punho de cobre. A pancada passa de quem apanhou para quem está perto.' },
});
// b.cacado -> a peça que ele deixa
export const LEND_DE = { noCego: 'bico', sangrador: 'bisturi', rebite: 'punho', craca: 'unha', falso: 'calada', corisca: 'trovao' };

Object.assign(LOJAS, {
  cumbuca: { nome: 'Remédios do Mestre Cumbuca', vende: ['remedio', 'tala', 'trapos', 'erva', 'balsamo', 'olhoCoruja', 'cheiroMato', 'pastaFolha'] },
  olinda: { nome: 'Padaria da Olinda', vende: ['pao', 'paoBrasa', 'sopa', 'boloTamara', 'moringa', 'lenha', 'pastilha', 'fioAzul'] },
  maresia: { nome: 'O Porão da Nhá Maresia', vende: ['cerveja', 'sopa', 'peixeAssado', 'conserva', 'moringa', 'lenco', 'amarras', 'gazuas', 'graxa'], ilegal: true },
  vidro: { nome: 'Vidros da Irmã Vidro', vende: ['frascoRaio', 'luneta', 'oculos', 'cantil', 'velaVigilia'] },
  feira: { nome: 'A troca das duas luas', vende: ['rojao', 'areiaCanta', 'mascaraLua', 'panoAzul', 'sandaliaDuna', 'doceSal', 'kohl', 'perfume', 'boloTamara', 'ferroCeu'] },
});
Object.assign(LUGAR_DA_LOJA, { cumbuca: 'beirafunda', olinda: 'queimada', maresia: 'porto', vidro: 'mosteiro', feira: 'feira' });
Object.assign(BIOMA_DE, { beirafunda: 'verde', feira: 'dunas' });
Object.assign(PRECO_LUGAR, { beirafunda: { sal: 2.2, trapos: 1.4, pao: 1.6, remedio: 0.7, erva: 0.6, madeira: 0.7, moringa: 0.5, faca: 1.3 }, feira: { vidroRaio: 2, madreperola: 1.8, pluma: 1.8, ferroCeu: 1.4, queijo: 2, salRosa: 1.8, vinhoArca: 2 } });
Object.assign(PRECO_LUGAR.forte, { acoAzul: 1.9, acoFrio: 1.5 }); Object.assign(PRECO_LUGAR.forja, { acoAzul: 1.4 }); Object.assign(PRECO_LUGAR.porto, { chapaNavio: 0.6 }); Object.assign(PRECO_LUGAR.arca, { lenteRaio: 1.9 }); Object.assign(PRECO_LUGAR.mosteiro, { vidroRaio: 1.2 });
if (PRECO_LUGAR.debaixo) Object.assign(PRECO_LUGAR.debaixo, { embrulho: 1.7 });

// ---------- os ícones ----------
const ESC = '#2a1a10', frasco = (q, e, cor, luz, rolha = '#a07848') => { q(ESC, 18, 7, 12, 12); q(rolha, 19.5, 8, 9, 6); q('#c8dcd8', 20, 13, 8, 6); e(ESC, 24, 31, 14, 13); e('#c8dcd8', 24, 31, 12.4, 11.4); e(cor, 24, 33, 11, 9); e(luz, 20, 30, 3.4, 4.4); q('rgba(255,255,255,.6)', 17, 23, 3, 6); };
const barra = (p, a, b, c) => { p(ESC, [5, 31], [32, 8], [44, 17], [44, 24], [17, 42], [5, 38]); p(a, [6.5, 31.5], [32, 10], [42, 17.5], [16.5, 38]); p(b, [6.5, 33], [16.5, 39], [16.5, 40.5], [6.5, 37.5]); p(c, [12, 30], [32, 13], [35, 15], [15, 32]); };
icone('florNoite', (g, q, e) => { const r = g.createRadialGradient(24, 20, 2, 24, 20, 20); r.addColorStop(0, 'rgba(180,170,255,.7)'); r.addColorStop(1, 'rgba(180,170,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 48, 48); q('#2e5a34', 22.5, 24, 3, 20); e('#3e7a44', 31, 36, 7, 3, -0.4); for (let i = 0; i < 6; i++) e(i % 2 ? '#e8e4ff' : '#b8b0f0', 24 + Math.cos(i * 1.05) * 8, 19 + Math.sin(i * 1.05) * 7, 7, 4, i * 1.05); e('#ffe890', 24, 19, 3.4, 3); });
icone('raizFunda', (g, q, e) => { g.lineCap = 'round'; for (const [w, c] of [[11, ESC], [8, '#9a6a3a'], [3, '#c8945a']]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(24, 10); g.quadraticCurveTo(34, 22, 22, 30); g.quadraticCurveTo(14, 36, 20, 44); g.stroke(); g.lineWidth = w * 0.45; g.beginPath(); g.moveTo(26, 26); g.lineTo(37, 34); g.moveTo(21, 31); g.lineTo(10, 33); g.stroke(); } e('#4e8a3c', 20, 7, 7, 3, 0.5); e('#6aa850', 29, 7, 7, 3, -0.5); });
icone('lodoAzul', (g, q, e) => { e(ESC, 24, 31, 18, 11); e('#2a6a8a', 24, 31, 16.4, 9.4); e('#4aa0c0', 20, 28, 9, 5); for (const [x, y, r] of [[15, 27, 3], [29, 30, 3.6], [23, 24, 2.6], [34, 34, 2]]) { e('#8ad8ec', x, y, r, r * 0.8); e('#e8ffff', x - 0.8, y - 0.8, 1, 0.8); } });
icone('balsamo', (g, q, e) => { pote(q, e, '#e8d8b0', '#fff4d4', '#8a6a3c'); e('#b8a8f0', 24, 31, 5, 4); e('#ffe890', 24, 31, 1.6, 1.4); });
icone('olhoCoruja', (g, q, e) => { frasco(q, e, '#8a7ae0', '#c8c0ff'); e('#fff0a0', 24, 34, 5, 5); e(ESC, 24, 34, 2.2, 3); });
icone('cheiroMato', (g, q, e) => { frasco(q, e, '#4e9a5a', '#9ae0a0'); e('#2e6a3c', 27, 35, 5, 2.4, -0.5); });
icone('caldoRuim', (g, q, e) => { e(ESC, 24, 30, 18, 11); e('#8a5a34', 24, 30, 16.4, 9.6); e(ESC, 24, 25, 16, 6); e('#5a5a2c', 24, 25, 14.4, 4.8); e('#8a8a40', 18, 25, 3, 1.6); e('#8a8a40', 29, 26, 2.2, 1.4); });
icone('acoAzul', (g, q, e, p) => { barra(p, '#5a86c0', '#2e4a78', '#c8e4ff'); });
icone('acoFrio', (g, q, e, p) => { barra(p, '#8a8e96', '#4e525a', '#d0d4da'); });
icone('fioAzul', (g, q, e) => { lata(q, e, '#5a5e68', '#8a8e98', '#3a5a8a'); for (let i = 0; i < 12; i++) q('#bcdcff', 14 + ((i * 29) % 20), 10 + ((i * 13) % 6), 2.4, 1.2); });
icone('chapaNavio', (g, q, e, p) => { p(ESC, [5, 12], [38, 6], [44, 34], [10, 43]); p('#8a4e34', [7, 13.5], [37, 8], [42, 33], [11, 41]); p('#a86a48', [10, 16], [35, 11], [36, 17], [11, 22]); for (const [x, y] of [[11, 17], [34, 12], [38, 31], [14, 37], [24, 25]]) { e('#4a2418', x, y, 2.2, 2.2); e('#d09a78', x - 0.5, y - 0.6, 1, 1); } p('#5a2e20', [20, 28], [30, 25], [33, 34], [22, 37]); });
icone('embrulho', (g, q, e) => { q(ESC, 7, 14, 34, 28); q('#c8a878', 8.5, 15.5, 31, 25); q('#dcc094', 8.5, 15.5, 31, 6); q('#f4f0e8', 21.5, 15.5, 5, 25); q('#f4f0e8', 8.5, 26, 31, 4); e('#f4f0e8', 18, 12, 6, 4, 0.4); e('#f4f0e8', 30, 12, 6, 4, -0.4); });
icone('rojao', (g, q, e, p) => { p(ESC, [24, 3], [33, 15], [15, 15]); p('#e8c048', [24, 5.5], [31, 14], [17, 14]); q(ESC, 16, 14, 16, 22); q('#c8403a', 17.5, 14.5, 13, 20); q('#3a6ab0', 17.5, 20, 13, 5); q('#e86a5a', 19, 14.5, 3, 20); q('#a07848', 23, 36, 2.4, 11); q('#ffd860', 27, 36, 2, 4); });
icone('areiaCanta', (g, q, e) => { frasco(q, e, '#e0b468', '#fbe0a0', '#2e6a8a'); g.strokeStyle = '#a87a38'; g.lineWidth = 1.4; for (const y of [31, 35, 39]) { g.beginPath(); g.moveTo(16, y); g.quadraticCurveTo(20, y - 3, 24, y); g.quadraticCurveTo(28, y + 3, 32, y); g.stroke(); } });
icone('mascaraLua', (g, q, e, p) => { e(ESC, 24, 25, 16, 19); e('#f0ead8', 24, 25, 14.4, 17.4); g.save(); g.beginPath(); g.rect(24, 0, 24, 48); g.clip(); e('#34406a', 24, 25, 14.4, 17.4); g.restore(); e(ESC, 17, 22, 4, 2.6); e('#f4e8a0', 31, 22, 4, 2.6); q(ESC, 19, 34, 10, 2); });
icone('lenteRaio', (g, q, e) => { e(ESC, 24, 24, 18, 18); e('#b88a3c', 24, 24, 16.4, 16.4); e('#bcd8e8', 24, 24, 13, 13); e('#e8f8ff', 20, 20, 6, 5, -0.5); g.strokeStyle = '#fff6b0'; g.lineWidth = 1.8; g.beginPath(); g.moveTo(28, 14); g.lineTo(24, 23); g.lineTo(29, 25); g.lineTo(25, 34); g.stroke(); });
icone('frascoRaio', (g, q, e) => { const r = g.createRadialGradient(24, 32, 2, 24, 32, 20); r.addColorStop(0, 'rgba(250,240,120,.8)'); r.addColorStop(1, 'rgba(250,240,120,0)'); g.fillStyle = r; g.fillRect(0, 0, 48, 48); frasco(q, e, '#4a5a9a', '#a0b8ff', '#b88a3c'); g.strokeStyle = '#fff6a0'; g.lineWidth = 2.2; g.beginPath(); g.moveTo(27, 23); g.lineTo(21, 32); g.lineTo(27, 33); g.lineTo(22, 41); g.stroke(); });
