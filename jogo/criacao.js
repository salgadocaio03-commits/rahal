// A tela de criar personagem (e a do barbeiro): cinco abas, a pessoa viva no meio, o retrato ao lado e as opções em miniatura.
// Tudo no controle, no teclado e no mouse. As escolhas e as cores ficam em aparencia.js; aqui é só a tela.
import { E, letra } from './entrada.js?v=94';
import * as AP from './aparencia.js?v=94';
import * as RET from './retrato.js?v=94';
const $ = id => document.getElementById(id), GUARDA = 'rahal-mvp-caras', MAX = 10;
const ROUPAS = [['trapo', 'Trapo'], ['viajante', 'Viajante'], ['armadura', 'Armadura']], GESTOS = [['parado', 'Parado'], ['anda', 'Andando'], ['corre', 'Correndo'], ['luta', 'Lutando']];
const QUADROS = { parado: [['parado'], 1], anda: [[1, 2, 3, 4, 5, 6, 7, 8].map(i => 'passo' + i), 11], corre: [[1, 2, 3, 4, 5, 6, 7, 8].map(i => 'corre' + i), 14], luta: [['parado', 'golpe1', 'golpe2', 'golpe3', 'golpe3', 'parado'], 6] };
const VISTA = { cic: { 6: 4 }, tat: { 7: 4 } };   // marca nas costas: a pessoa vira para mostrar
const TECLA = (t, p) => `<kbd>${letra(E.usaPad ? p : t, E.usaPad)}</kbd>`;
export const guardadas = () => { try { return JSON.parse(localStorage.getItem(GUARDA) || '[]').map(t => { try { return AP.deTexto(t); } catch (e) { return null; } }).filter(Boolean); } catch (e) { return []; } };
const grava = l => { try { localStorage.setItem(GUARDA, JSON.stringify(l.slice(0, MAX).map(AP.texto))); } catch (e) { /* sem espaço no navegador */ } };

export function criaCriacao(C) {
  let T = null;   // { cara, aba, sel, abas, modo, dir, roupa, gesto, t, aoFim, aoSair }
  let sujo = true, minis = new Map(), fila = [], rep = 0, padAntes = false, retratoOk = false, seloPad = null;
  const caixa = () => $('criacao'), c = () => T.cara;
  const abas = () => T.abas.map(id => [id, (AP.NOME_ABA[c().raca] || {})[id] || AP.ABAS.find(a => a[0] === id)[1]]);
  // ---------- as linhas de cada aba ----------
  function linhas() {
    const l = [];
    if (T.aba === 'raca') {
      l.push({ id: 'raca', nome: 'Raça', tipo: 'raca' }, { id: 'pronto', nome: 'Já prontos', tipo: 'prontos' });
      const g = guardadas(); l.push({ id: 'guardada', nome: 'As suas', tipo: 'guardadas', vazio: !g.length });
      l.push({ id: 'guardar', nome: 'Guardar esta pessoa', tipo: 'botao', f: guarda }, { id: 'levar', nome: 'Levar como texto', tipo: 'botao', f: levar }, { id: 'colar', nome: 'Trazer de um texto', tipo: 'botao', f: trazer });
    } else {
      if (T.aba === 'antes') l.push({ id: 'nome', nome: 'Nome', tipo: 'nome' });
      for (const o of AP.visiveis(c(), T.aba)) if (!T.nao.includes(o.id)) l.push(o);
    }
    l.push({ id: 'fim', nome: T.fim, tipo: 'botao', grande: true, f: termina });
    return l;
  }
  function valor(o) {
    const v = c()[o.id];
    if (o.tipo === 'cor') return `<span class="crCores">${(o.nada ? ['<i data-v="0" class="nada' + (v ? '' : ' sel') + '"></i>'] : []).join('')}${o.op.map((x, i) => { const k = i + (o.nada ? 1 : 0); return `<i data-v="${k}" class="${k === v ? 'sel' : ''}" style="background:${x[1]}"></i>`; }).join('')}</span><em>${AP.nomeDaOp(o, v)}</em>`;
    if (o.tipo === 'passo') return `<span class="crPasso">${o.op.map((x, i) => `<i data-v="${i}" class="${i === v ? 'sel' : ''}"></i>`).join('')}</span><em>${o.op[v]}</em>`;
    if (o.tipo === 'raca') return `<span class="crRacas">${Object.entries(C.racas).map(([k, r]) => `<b data-raca="${k}" class="${k === c().raca ? 'sel' : ''}">${r.nome}</b>`).join('')}</span>`;
    if (o.tipo === 'prontos') return `<span class="crTrio">${AP.PRONTOS.map((p, i) => (p.raca === c().raca ? `<b data-pronto="${i}" class="${i === T.pronto ? 'sel' : ''}">${p.nome}</b>` : '')).join('')}</span>`;
    if (o.tipo === 'guardadas') { const g = guardadas(); return g.length ? `<span class="crTrio">${g.map((p, i) => `<b data-guardada="${i}" class="${i === T.guardada ? 'sel' : ''}">${p.nome || 'Sem nome'}</b>`).join('')}</span>` : '<em>Nenhuma ainda</em>'; }
    if (o.tipo === 'nome') return `<input id="crNome" maxlength="16" autocomplete="off" spellcheck="false" placeholder="Escreva um nome"><u data-seta="1" title="Outro nome">↻</u>`;
    if (o.tipo === 'botao') return '';
    return `<u data-seta="-1">‹</u><em>${AP.nomeDaOp(o, v)}</em><u data-seta="1">›</u>`;
  }
  function conta() {   // o texto embaixo das opções
    const o = T.l[T.sel], P = AP.PASSADOS[c().passado], M = AP.MOTIVOS[c().motivo];
    if (T.aba === 'raca') return o.tipo === 'guardadas' && !o.vazio ? 'Esquerda e direita escolhem. ' + TECLA('Del', 'R3') + ' apaga a que está marcada.' : C.racas[c().raca].desc;
    if (o.id === 'passado') return `${P[2]} <b>${P[4]}: já sabe um pouco.</b>`;
    if (o.id === 'motivo') return M[2];
    if (o.id === 'voz') return 'Muda o som da sua voz quando grita e quando fala.';
    if (o.id === 'nome') return 'Quem é próximo de você vai usar este nome.';
    if (o.tipo === 'passo') return 'Só muda o jeito do corpo. Não muda a força.';
    return T.dica || '';
  }
  function monta() {
    T.l = linhas(); T.sel = Math.max(0, Math.min(T.l.length - 1, T.sel));
    $('crAbas').innerHTML = `<small>${TECLA('Q', 'LB')}</small>` + abas().map(([id, n]) => `<button data-aba="${id}" class="${id === T.aba ? 'sel' : ''}">${n}</button>`).join('') + `<small>${TECLA('E', 'RB')}</small>`;
    $('crLista').innerHTML = T.l.map((o, i) => `<div class="crL${i === T.sel ? ' sel' : ''}${o.tipo === 'botao' ? ' bt' : ''}${o.grande ? ' gr' : ''}" data-i="${i}"><span>${o.nome}</span>${valor(o)}</div>`).join('');
    const inp = $('crNome'); if (inp) { inp.value = c().nome; inp.oninput = () => { c().nome = T.nomeMeu = AP.limpaNome(inp.value); $('crQuem').textContent = c().nome; }; inp.onkeydown = e => { e.stopPropagation(); if (e.key === 'Enter' || e.key === 'Escape') { inp.blur(); E.apertou.clear(); } }; inp.onblur = () => { if (T) inp.value = c().nome; }; }
    $('crConta').innerHTML = conta(); $('crQuem').textContent = c().nome;
    $('crTitulo').textContent = T.titulo; seloPad = E.usaPad;
    $('crPe').innerHTML = `<span>${TECLA('Z X', 'analógico direito')} gira</span><span>${TECLA('F', 'X')} roupa: ${ROUPAS[T.roupa][1]}</span><span>${TECLA('G', 'RT')} ${GESTOS[T.gesto][1].toLowerCase()}</span>` + (T.sorteia ? `<span>${TECLA('R', 'Y')} sorteia tudo</span><span>${TECLA('T', 'LT')} sorteia esta aba</span>` : '') + `<span>${TECLA('Esc', 'B')} volta</span>`;
    miniaturas(); sujo = true;
    const s = $('crLista').querySelector('.crL.sel'); if (s) s.scrollIntoView({ block: 'nearest' });
  }
  // ---------- as opções em miniatura: o mesmo retrato, com cada escolha no lugar ----------
  const SEM_MINI = ['corpo', 'voz', 'passado', 'motivo'];
  function miniaturas() {
    const o = T.l[T.sel], cx = $('crMinis'); fila = []; cx.innerHTML = '';
    let l = [];
    if (o.op && !o.tipo && !SEM_MINI.includes(o.id)) l = Array.from({ length: AP.quantas(o) }, (_, v) => [{ ...c(), [o.id]: v }, v === c()[o.id], AP.nomeDaOp(o, v), 'data-v="' + v + '"']);
    else if (o.tipo === 'prontos') l = AP.PRONTOS.map((p, i) => [p, i === T.pronto, p.nome, 'data-pronto="' + i + '"']).filter(x => x[0].raca === c().raca);
    else if (o.tipo === 'guardadas') l = guardadas().map((p, i) => [p, i === T.guardada, p.nome || 'Sem nome', 'data-guardada="' + i + '"']).filter(x => x[0].raca === c().raca);
    cx.classList.toggle('on', l.length > 0);
    for (const [cara, sel, nome, dado] of l) {
      const f = document.createElement('figure'); f.className = sel ? 'sel' : ''; f.innerHTML = `<canvas width="120" height="120" ${dado}></canvas><figcaption>${nome}</figcaption>`; cx.appendChild(f);
      const cv = f.firstChild, k = AP.texto({ ...cara, nome: '', voz: 0, passado: 0, motivo: 0, altura: 4, porte: 4 }) + T.roupa, ja = minis.get(k);
      if (ja) cv.getContext('2d').drawImage(ja, 0, 0); else fila.push([cv, cara, k]);
      if (sel) setTimeout(() => f.scrollIntoView({ block: 'nearest' }), 0);
    }
  }
  const RECORTE = { tat: 1, colar: 1, cic: 1, pin: 1, num: 1, mancha: 1 };
  function umaMini() {
    const x = fila[0]; if (!x) return; const o = T.l[T.sel];
    if (!RET.pinta(x[0], x[1], C.roupa(ROUPAS[T.roupa][0], x[1]), RECORTE[o.id] ? [25, 10, 300, 300] : RET.ROSTO)) return;
    fila.shift(); const g = document.createElement('canvas'); g.width = g.height = 120; g.getContext('2d').drawImage(x[0], 0, 0); if (minis.size > 300) minis.clear(); minis.set(x[2], g);
  }
  // ---------- mexer ----------
  function poe(o, v) {
    const n = AP.quantas(o); v = o.tipo === 'passo' ? Math.max(0, Math.min(n - 1, v)) : (v % n + n) % n; if (c()[o.id] === v) return;
    c()[o.id] = v; T.pronto = T.guardada = -1; const d = (VISTA[o.id] || {})[v]; if (d !== undefined) T.dir = d; else if (T.dir === 4 && VISTA[o.id]) T.dir = 0;
    C.som.menu(); if (o.id === 'voz') C.voz(c()); monta();
  }
  function trocaCara(n, extra = {}) { T.cara = AP.arruma(n); Object.assign(T, { pronto: -1, guardada: -1 }, extra); C.som.menu(); monta(); }
  function trocaRaca(k) { if (k === c().raca) return; T.rascunho[c().raca] = c(); const meu = T.nomeMeu; trocaCara(T.rascunho[k] || AP.PRONTOS.find(p => p.raca === k)); if (meu) { c().nome = meu; monta(); } }
  function muda(o, d) {
    if (!o || o.tipo === 'botao') return;
    if (o.tipo === 'raca') { const k = Object.keys(C.racas), i = k.indexOf(c().raca); return trocaRaca(k[(i + d + k.length) % k.length]); }
    if (o.tipo === 'prontos') { const l = AP.PRONTOS.map((p, i) => i).filter(i => AP.PRONTOS[i].raca === c().raca), i = l.indexOf(T.pronto), n = l[(i + (i < 0 && d < 0 ? 0 : d) + l.length) % l.length]; return trocaCara(AP.PRONTOS[n], { pronto: n }); }
    if (o.tipo === 'guardadas') { const g = guardadas(); if (!g.length) return C.som.nao(); const n = ((T.guardada < 0 && d < 0 ? 0 : T.guardada) + d + g.length) % g.length; return trocaCara(g[n], { guardada: n }); }
    if (o.tipo === 'nome') { let n; do n = AP.nomeAoAcaso(c()); while (n === c().nome); c().nome = n; T.nomeMeu = null; C.som.menu(); return monta(); }
    poe(o, c()[o.id] + d);
  }
  function aba(d) { const i = T.abas.indexOf(T.aba); T.aba = T.abas[(i + d + T.abas.length) % T.abas.length]; T.sel = 0; T.dica = ''; C.som.menu(); monta(); }
  function sorteia(so) { if (!T.sorteia) return; if (so && T.aba === 'raca') so = null; trocaCara({ ...AP.sorteia(c(), so), ...(c().gratis ? { gratis: true } : {}) }); C.som.achou(); }
  function guarda() {
    const g = guardadas(); if (g.length >= MAX) { C.som.nao(); C.aviso('Já há dez pessoas guardadas. Apague uma antes.', 3); return; }
    if (g.some(x => AP.texto(x) === AP.texto(c()))) { C.som.nao(); C.aviso('Esta já está guardada.', 2); return; }
    g.push(AP.arruma(c())); grava(g); T.guardada = g.length - 1; C.som.achou(); C.aviso('Guardada. Ela fica neste computador.', 2.5); monta();
  }
  function apaga() { const g = guardadas(); if (T.guardada < 0 || !g[T.guardada]) return C.som.nao(); g.splice(T.guardada, 1); grava(g); T.guardada = -1; C.som.menu(); monta(); }
  function levar() { C.abreMenu({ titulo: 'Levar como texto', html: '<p>Copie e guarde, ou mande para alguém:</p><textarea id="caraTexto" readonly></textarea>', opcoes: [{ txt: 'Pronto', f: () => {} }], aoVoltar: () => {} }); $('caraTexto').value = AP.texto(c()); $('caraTexto').select(); }
  function trazer() {
    C.abreMenu({ titulo: 'Trazer de um texto', html: '<p>Cole aqui o texto do personagem:</p><textarea id="caraCola"></textarea>', aoVoltar: () => {}, opcoes: [
      { txt: 'Usar', manter: true, f: () => { let n; try { n = AP.deTexto($('caraCola').value); } catch (e) { C.som.nao(); C.aviso('Esse texto não é um personagem.', 2.5); return; } C.fechaMenu(); trocaCara(n); } }, { txt: 'Voltar', f: () => {} }] });
    $('caraCola').focus();
  }
  function termina() { if (T.aoFim(AP.arruma(c())) !== false) fecha(); }
  function ok(o) { if (o.tipo === 'botao') { C.som.menu(); o.f(); } else if (o.tipo === 'nome' && !E.usaPad) { $('crNome').focus(); $('crNome').select(); } else muda(o, 1); }

  function abre(x) {
    T = { aba: x.abas[0], sel: 0, dir: 0, roupa: 0, gesto: 0, t: 0, pronto: -1, guardada: -1, rascunho: {}, nao: [], fim: 'Começar', titulo: 'Quem é você?', sorteia: true, ...x, cara: AP.arruma(x.cara) };
    caixa().classList.add('on'); E.apertou.clear(); rep = 0.2; retratoOk = false; monta();
  }
  function fecha() { if (!T) return; T = null; fila = []; minis.clear(); caixa().classList.remove('on'); if (document.activeElement) document.activeElement.blur(); C.fechou(); }
  function volta() { const f = T.aoSair; C.som.menu(); fecha(); if (f) f(); }

  // ---------- cada passo ----------
  const t = k => E.apertou.has(k), p = i => E.pad.aperta.has(i);
  let preso = 0;
  function passo(dt) {
    if (seloPad !== E.usaPad) monta();
    T.t += dt; umaMini(); pintaTudo();
    if (document.activeElement && document.activeElement.id === 'crNome') { if (E.usaPad && E.pad.aperta.size) $('crNome').blur(); else return; }
    if (rep > 0) { rep -= dt; if (!E.apertou.size && !E.pad.aperta.size) { /* ainda esperando */ } else if (rep > 0.1) return; }
    const sx = E.pad.x > 0.6 ? 1 : E.pad.x < -0.6 ? -1 : 0, sy = E.pad.y > 0.6 ? 1 : E.pad.y < -0.6 ? -1 : 0, segX = (E.teclas.has('ArrowRight') || E.teclas.has('KeyD') ? 1 : 0) - (E.teclas.has('ArrowLeft') || E.teclas.has('KeyA') ? 1 : 0) || sx, segY = (E.teclas.has('ArrowDown') || E.teclas.has('KeyS') ? 1 : 0) - (E.teclas.has('ArrowUp') || E.teclas.has('KeyW') ? 1 : 0) || sy;
    const novoX = t('ArrowRight') || t('KeyD') ? 1 : t('ArrowLeft') || t('KeyA') ? -1 : sx && sx !== padAntes.x ? sx : 0, novoY = t('ArrowDown') || t('KeyS') ? 1 : t('ArrowUp') || t('KeyW') ? -1 : sy && sy !== padAntes.y ? sy : 0;
    padAntes = { x: sx, y: sy }; let dx = novoX, dy = novoY;
    if (dx || dy) preso = 0; else if (segX || segY) { preso += dt; if (preso > 0.42) { preso -= 0.11; dx = segX; dy = segY; } } else preso = 0;
    if (dy) { T.sel = (T.sel + dy + T.l.length) % T.l.length; C.som.menu(); return monta(); }
    if (dx) return muda(T.l[T.sel], dx);
    if (t('KeyQ') || p(4)) return aba(-1); if (t('KeyE') || p(5)) return aba(1);
    if (t('KeyR') || p(3)) return sorteia(null); if (t('KeyT') || p(6)) return sorteia(T.aba);
    if (t('KeyF') || p(2)) { T.roupa = (T.roupa + 1) % ROUPAS.length; C.som.menu(); return monta(); }
    if (t('KeyG') || p(7)) { T.gesto = (T.gesto + 1) % GESTOS.length; T.t = 0; C.som.menu(); return monta(); }
    if (t('KeyX') || E.pad.vira && E.pad.vira[0] > 0.3) gira(1); else if (t('KeyZ') || E.pad.vira && E.pad.vira[0] < -0.3) gira(-1);
    if ((t('Delete') || p(11)) && T.l[T.sel].tipo === 'guardadas') return apaga();
    if (t('KeyC') || p(9)) { C.som.menu(); return termina(); }
    if (t('Enter') || t('Space') || p(0)) return ok(T.l[T.sel]);
    if (t('Escape') || t('Backspace') || p(1)) return volta();
  }
  function gira(d) { T.dir = (T.dir + d + 8) % 8; }
  let ultimo = '';
  function pintaTudo() {
    const [qs, vel] = QUADROS[GESTOS[T.gesto][0]], q = qs[Math.floor(T.t * vel) % qs.length], r = C.roupa(ROUPAS[T.roupa][0], c());
    const ok1 = C.pinta($('crBoneco'), c(), ROUPAS[T.roupa][0], q, T.dir, T.gesto === 3), ch = JSON.stringify(c()) + T.roupa;
    caixa().classList.toggle('vem', !ok1);
    if (sujo || ch !== ultimo || !retratoOk) { retratoOk = RET.pinta($('crRetrato'), c(), r); ultimo = ch; sujo = false; }
  }
  // ---------- mouse ----------
  function liga() {
    const cx = caixa(); let arrasta = null;
    cx.addEventListener('click', e => {
      if (!T || C.menuAberto()) return; const a = e.target.closest('[data-aba]'), li = e.target.closest('.crL'), d = e.target.dataset;
      if (a) { T.aba = a.dataset.aba; T.sel = 0; C.som.menu(); return monta(); }
      if (e.target.closest('#crMinis')) { const o = T.l[T.sel]; if (d.v !== undefined) poe(o, +d.v); else if (d.pronto) trocaCara(AP.PRONTOS[+d.pronto], { pronto: +d.pronto }); else if (d.guardada) trocaCara(guardadas()[+d.guardada], { guardada: +d.guardada }); return; }
      if (!li) return; const i = +li.dataset.i, o = T.l[i], mudou = i !== T.sel; T.sel = i;
      if (d.raca) trocaRaca(d.raca); else if (d.pronto) trocaCara(AP.PRONTOS[+d.pronto], { pronto: +d.pronto }); else if (d.guardada) trocaCara(guardadas()[+d.guardada], { guardada: +d.guardada });
      else if (d.v !== undefined) { if (c()[o.id] === +d.v) { if (mudou) monta(); } else poe(o, +d.v); } else if (d.seta) muda(o, +d.seta); else if (o.tipo === 'botao') ok(o); else if (o.tipo === 'nome') { if (e.target.id !== 'crNome') monta(); } else if (mudou) { C.som.menu(); monta(); }
    });
    const b = $('crBoneco'); b.addEventListener('mousedown', e => { arrasta = e.clientX; }); addEventListener('mouseup', () => { arrasta = null; });
    addEventListener('mousemove', e => { if (T && arrasta !== null && Math.abs(e.clientX - arrasta) > 34) { gira(e.clientX > arrasta ? 1 : -1); arrasta = e.clientX; } });
    b.addEventListener('wheel', e => { if (T) gira(e.deltaY > 0 ? 1 : -1); e.preventDefault(); }, { passive: false });
  }
  liga();
  return { abre, fecha, passo, aberto: () => !!T, estado: () => T };
}
