// 02/01/2027: o desfecho. Ninguém manda a pessoa terminar: quando ela quiser, na pausa (Voltar ao início), encerra a história, e o jogo conta a
// vida que ELA teve, com o que aconteceu de verdade nesta partida. Depois dá para continuar vivendo, como se nada fosse. Não é tarefa nem prêmio,
// e nenhum mistério ganha resposta aqui. Cada frase sai do estado do jogo; frase nova entra em capitulos().
// As histórias encerradas ficam na parede do menu inicial (localStorage 'rahal-historias', as doze últimas).
import { PASSADOS } from './aparencia.js?v=96';
const CHAVE = 'rahal-historias';
const DE_ONDE = { carregador: 'quem levava o peso dos outros', cacador: 'quem caçava nas dunas', ferreiro: 'quem batia ferro onde mandavam', soldado: 'quem aprendeu a sair da linha', curandeiro: 'quem fechava ferida', ladrao: 'quem tinha a mão leve' };
const DONO = { moradores: 'virou rua, com roupa no varal', ferrugem: 'ganhou bandeira vermelha e guarda na porta', brasa: 'continuou do Brasa', correntes: 'continuou das Correntes', vazio: 'ficou para o vento', fendas: 'voltou para os Filhos do Sal', bandidos: 'trocou de bandido, e só' };
const LUG = { acampamento: 'O acampamento', encruzilhada: 'A encruzilhada', tuneis: 'Os túneis', raspagem: 'A Raspagem' };

export function criaFim(C) {
  const { G, eu } = C, n = o => Object.values(o || {}).filter(Boolean).length;
  const nome = () => (eu.cara && eu.cara.nome) || '';
  const dias = () => (G.dia === 1 ? 'um dia só' : G.dia + ' dias');
  // de que jeito a pessoa vai ser lembrada: o caminho em que mais andou
  function caminho() {
    const q = G.fac && G.fac.q, l = [
      ['mestre', G.fac && G.fac.p >= 2 ? 5 : 0], ['comerciante', (G.com ? G.com.total : 0) / 350], ['lutador', n(G.solo && G.solo.v) * 1.4 + C.bichos() * 1.6], ['base', C.pecas() / 7],
      ['cacador', (G.presos || 0) * 1.1], ['fora', G.rep.bandidos > 0.5 && G.rep.ferrugem < 0 ? 3.2 : 0], ['gente', G.rep.moradores > 0.6 ? 2 : 0]];
    const [k, v] = l.sort((a, b) => b[1] - a[1])[0]; if (v < 1) return ['andarilho', 'Quem andou'];
    return [k, { mestre: 'Gente de ' + (q ? C.grupo(q).replace(/^[ao]s? /, '') : 'bandeira'), comerciante: 'Quem levava de um lado para o outro', lutador: 'Quem ninguém chamava para brigar duas vezes', base: 'Quem fincou uma estaca', cacador: 'Quem trazia gente nas costas', fora: 'Quem vivia fora da lei', gente: 'Gente da rua' }[k]];
  }
  const COMO = {
    andarilho: ['Não juntou ouro, nem bandeira, nem muro.', 'Juntou caminho.'], mestre: () => ['Aceitou uma bandeira e subiu até onde ela deixava.', 'Quando falavam ' + C.grupo(G.fac.q) + ', era o seu rosto que vinha na cabeça.'],
    comerciante: ['Um bicho, um fardo, uma estrada. Depois outra.', 'Houve semana em que uma praça inteira só comeu porque você chegou.'], lutador: ['Chamaram para brigar. Você foi.', 'Depois de um tempo, chamavam de longe e com educação.'],
    base: ['Escolheu um pedaço de areia que ninguém queria.', 'Hoje tem parede, tem fogo, e tem gente que chama aquilo de endereço.'], cacador: ['O rosto no cartaz, o peso nas costas, a porta do posto.', 'Nenhum deles pesava o que o papel dizia.'],
    fora: ['A lei do deserto tem dono. Você não era do dono.', 'O bando guardava um lugar perto do fogo, e não perguntava.'], gente: ['Não mandou em ninguém.', 'Mas a rua inteira sabia o seu nome, e o seu lugar na fila do poço.'] };
  function capitulos() {
    const c = eu.cara || {}, p = PASSADOS[c.passado], l = [], q = (pagina, ...linhas) => l.push({ pagina, dura: 9 + linhas.length, linhas: linhas.filter(Boolean) });
    q('correntes', (nome() ? nome() + '. ' : '') + 'Saiu da mina com um trapo nas pernas e os pés no chão.', p && !c.antiga ? 'Antes disso, era ' + DE_ONDE[p[0]] + '.' : 'Do que era antes, nunca falou muito.');
    const J = C.juntos(); if (J.length || C.cao()) q(C.cao() ? 'biscoito' : 'guilda', J.length > 1 ? 'Nunca mais andou só: ' + J.slice(0, -1).join(', ') + ' e ' + J[J.length - 1] + ' iam junto.' : J.length ? 'O ' + J[0] + ' podia ter ido embora qualquer dia. Não foi.' : '', C.cao() ? 'O Biscoito dormia atravessado na porta, para saber quem saía.' : '');
    else q('pontofinal', 'Andou sem companhia.', 'Nas estradas, isso também é um jeito de ser conhecido.');
    const k = caminho()[0], t = COMO[k]; q({ mestre: 'postoferrugem', comerciante: 'guilda', lutador: 'ossada', base: 'cidades', cacador: 'ferrugem', fora: 'acampamento', gente: 'cisterna', andarilho: 'salina' }[k], ...(typeof t === 'function' ? t() : t));
    const D = G.donos && G.donos.l || {}, mud = Object.keys(LUG).filter(k => D[k] && DONO[D[k].dono] && !(k === 'acampamento' && D[k].dono === 'brasa') && !(['tuneis', 'raspagem'].includes(k) && D[k].dono === 'correntes'));
    if (mud.length) q('acampamento', ...mud.slice(0, 2).map(k => LUG[k] + ' ' + (k === 'tuneis' ? { ferrugem: 'ganharam bandeira vermelha', vazio: 'ficaram para o vento', moradores: 'viraram passagem, com lampião aceso', fendas: 'ficaram com os Filhos do Sal' }[D[k].dono] || 'mudaram de dono' : DONO[D[k].dono]) + '.'), 'Você passou por lá, e deu para notar.');
    else q('estacao', 'Os lugares continuaram com os mesmos donos.', 'O deserto é grande. Nem tudo cabe numa vida.');
    const falta = C.falta(), marcas = (G.dest && G.dest.marcas || []).length; if (falta || marcas) q('voce', falta ? 'Perdeu ' + falta + ' no caminho, e aprendeu a andar de outro jeito.' : marcas > 1 ? 'O corpo guardou a conta: ' + (marcas > 3 ? 'muita' : marcas === 2 ? 'duas' : 'três') + ' cicatrizes' + (marcas > 3 ? '' : '') + '.' : 'O corpo guardou uma cicatriz.', 'Quando perguntavam, a história saía diferente a cada vez.');
    const s = n(G.seg && G.seg.ouvi); q('torre', s > 24 ? 'Juntou o que cada um contava, e guardou o que entendeu.' : s > 8 ? 'Ouviu pedaços de uma história maior que a sua.' : 'Do que houve com o mar, ouviu pouco.', 'A Torre continua lá, com a luz acesa. Quem sabe, não conta. Quem conta, não sabe.');
    q(null, 'Foram ' + dias() + '.', 'Rahal quer dizer o que anda.'); return l;
  }
  // a conta da vida, para o menu (aqui pode ter número)
  function conta() {
    const com = G.com ? G.com.total : 0;
    return [['Dias', G.dia], ['Lugares que conheceu', (G.lemb || []).filter(l => /^l_/.test(l.k || '')).length], ['Páginas do mundo', n(G.lore)], ['Inimigos derrubados', (G.resp && G.resp.n) || 0], ['Procurados entregues', G.presos || 0], ['Mestres vencidos', n(G.solo && G.solo.v)], ['Feras de nome', C.bichos()],
      ['Ganho em comércio', com + ' cunhas'], ['Peças erguidas na base', C.pecas()], ['Cunhas no bolso', eu.corpo.cunhas]].filter(([t, v], i) => i < 4 || v && v !== '0 cunhas');
  }
  const html = () => `<div class="fimConta"><h3>${(nome() || 'Ninguém').replace(/[<>&]/g, '')}</h3><p><i>${caminho()[1]}</i></p><table>${conta().map(([t, v]) => `<tr><td>${t}</td><td>${v}</td></tr>`).join('')}</table></div>`;
  const historias = () => { try { const l = JSON.parse(localStorage.getItem(CHAVE) || '[]'); return Array.isArray(l) ? l.filter(h => h && typeof h === 'object') : []; } catch (e) { return []; } };
  function guarda() { const l = historias().filter(h => h.id !== G.fimId); G.fimId = G.fimId || Date.now(); l.unshift({ id: G.fimId, nome: nome().slice(0, 24), dias: G.dia, foi: caminho()[1], foto: C.foto() || '' }); try { localStorage.setItem(CHAVE, JSON.stringify(l.slice(0, 12))); } catch (e) { /* sem espaço: a história foi contada do mesmo jeito */ } }
  const txt = s => String(s || '').replace(/[<>&"]/g, '');
  const parede = () => `<div class="historias">${historias().map(h => `<div>${/^data:image\/jpeg;base64,[\w+/=]+$/.test(h.foto) ? `<img src="${h.foto}" alt="">` : ''}<b>${txt(h.nome) || 'Ninguém'}</b><small>${txt(h.foi)} · ${+h.dias || 1} ${+h.dias === 1 ? 'dia' : 'dias'}</small></div>`).join('')}</div>`;
  return { capitulos, conta, html, guarda, historias, parede, caminho };
}
