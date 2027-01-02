// 30/12/2026: "Jogar sem internet": guarda o jogo inteiro no navegador. A lista sai de tools/offline.py; quem usa o que foi guardado é o sw.js.
// Baixa de novo só o que mudou, continua de onde parou, e só troca a versão guardada quando a nova chegou inteira.
const V = +new URL(import.meta.url).searchParams.get('v'), BASE = new URL('../', import.meta.url).href, VELHA = BASE + 'experimentos/mvp-deserto/', META = 'rahal-lista', ARQ = 'rahal-arquivos', JUNTOS = 10;
const TIPO = { js: 'text/javascript', html: 'text/html; charset=utf-8', json: 'application/json', png: 'image/png', jpg: 'image/jpeg', woff2: 'font/woff2', ttf: 'font/ttf' };
export const da = () => 'serviceWorker' in navigator && 'caches' in window && !!(window.crypto && crypto.subtle);
export const est = { fase: 'nada', feito: 0, total: 0, erro: '', v: 0 };   // nada, baixando, pronto, velho (há versão nova), erro
const chave = m => BASE + '__arq/' + m, mega = n => Math.round(n / 1e6);
let avisa = () => {}; export const aoMudar = f => { avisa = f; };
const marca = async b => [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join('').slice(0, 20);
const guardada = async () => { const r = await (await caches.open(META)).match(BASE + '__lista'); return r ? r.json() : null; };
export async function olha() {   // como está agora
  if (!da() || est.fase === 'baixando') return est;
  try { const l = await caches.has(META) && await guardada(); est.v = l ? l.v : 0; est.fase = !l ? (await caches.has(META) && await (await caches.open(META)).match(VELHA + '__lista') ? 'velho' : 'nada') : l.v < V ? 'velho' : 'pronto'; } catch (e) { est.fase = 'nada'; }
  return est;
}
async function um(cx, caminho, [m, tam], v) {
  let falha; for (let i = 0; i < 7; i++) {
    try {
      const r = await fetch(new URL(caminho, BASE).href + '?v=' + v, { cache: i ? 'reload' : 'default' }); if (!r.ok) throw new Error('resposta ' + r.status);
      const b = await r.arrayBuffer(); if (b.byteLength !== tam || await marca(b) !== m) throw new Error('veio diferente');
      await cx.put(chave(m), new Response(b, { headers: { 'Content-Type': TIPO[caminho.split('.').pop()] || 'application/octet-stream' } })); return;
    } catch (e) { falha = e; if (e.name === 'QuotaExceededError') break; await new Promise(f => setTimeout(f, Math.min(8000, 600 * (i + 1) ** 2))); }
  }
  throw falha;
}
export async function baixa() {
  if (est.fase === 'baixando') return; Object.assign(est, { fase: 'baixando', feito: 0, total: 0, erro: '' }); avisa();
  try {
    const l = await fetch(BASE + 'offline.json?x=' + Date.now(), { cache: 'no-store' }).then(r => { if (!r.ok) throw new Error('sem a lista'); return r.json(); });
    try { await navigator.storage.persist(); } catch (e) { /* o navegador decide */ }
    const cx = await caches.open(ARQ); for (const r of await cx.keys()) if (r.url.startsWith(VELHA)) { const x = await cx.match(r); if (x) await cx.put(chave(r.url.split('/__arq/')[1]), x); await cx.delete(r); }   // 02/01/2027: o jogo mudou de endereço; o que já foi baixado vem junto
    const tem = new Set((await cx.keys()).map(r => r.url)), tudo = Object.entries(l.f), vistos = new Set();
    est.total = 0; const falta = []; for (const [c, q] of tudo) { if (vistos.has(q[0])) continue; vistos.add(q[0]); est.total += q[1]; if (tem.has(chave(q[0]))) est.feito += q[1]; else falta.push([c, q]); }
    const pesa = est.total - est.feito; try { const e = await navigator.storage.estimate(); if (e.quota - e.usage < pesa * 1.05) throw Object.assign(new Error(), { name: 'QuotaExceededError' }); } catch (e) { if (e.name === 'QuotaExceededError') throw e; }
    avisa(); let ruim = null;
    await Promise.all(Array.from({ length: JUNTOS }, async () => { while (falta.length && !ruim) { const [c, q] = falta.shift(); try { await um(cx, c, q, l.v); est.feito += q[1]; avisa(); } catch (e) { ruim = e; } } }));
    if (ruim) throw ruim;
    await navigator.serviceWorker.register(BASE + 'sw.js', { updateViaCache: 'none' }); const reg = await navigator.serviceWorker.ready;
    const f = Object.fromEntries(tudo.map(([c, q]) => [new URL(c, BASE).pathname, q[0]]));
    await (await caches.open(META)).put(BASE + '__lista', new Response(JSON.stringify({ v: l.v, f }), { headers: { 'Content-Type': 'application/json' } })); reg.active.postMessage('releia');
    for (const r of await cx.keys()) if (!vistos.has(r.url.split('/__arq/')[1])) await cx.delete(r);   // o que nenhuma versão usa mais
    await (await caches.open(META)).delete(VELHA + '__lista'); for (const r of await navigator.serviceWorker.getRegistrations()) if (r.scope === VELHA) await r.unregister();
    est.v = l.v; est.fase = 'pronto';
  } catch (e) { est.fase = 'erro'; est.erro = e.name === 'QuotaExceededError' ? 'Falta espaço no disco para guardar o jogo.' : 'A internet falhou no meio. O que já veio ficou guardado: é só continuar.'; }
  avisa();
}
export const conta = () => ({ feito: mega(est.feito), total: mega(est.total), parte: est.total ? est.feito / est.total : 0 });
