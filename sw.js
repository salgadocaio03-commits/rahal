// 30/12/2026: o jogo sem internet. Só existe no navegador de quem apertou "Jogar sem internet" (offline.js).
// Com internet a página vem sempre do site, então versão nova nunca fica presa. O que foi baixado só é usado quando o carimbo (?v=) é o mesmo, ou quando a internet falta.
const BASE = self.registration.scope, META = 'rahal-lista', ARQ = 'rahal-arquivos';
let lista = null, quando = 0;
async function le() {   // a lista do que está guardado: { v, f: { endereço: marca } }
  if (lista && Date.now() - quando < 5000) return lista;
  const r = await (await caches.open(META)).match(BASE + '__lista'); lista = r ? await r.json() : null; quando = Date.now(); return lista;
}
async function guardado(caminho) { const l = await le(), m = l && l.f[caminho]; return m ? (await caches.open(ARQ)).match(BASE + '__arq/' + m) : null; }
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('message', e => { if (e.data === 'releia') { lista = null; } });
async function pagina(req) {
  const minha = await guardado(new URL('index.html', BASE).pathname); if (!minha) return fetch(req);
  const corte = new AbortController(), t = setTimeout(() => corte.abort(), 5000);   // internet ruim: não espera para sempre
  try { const r = await fetch(req.url, { signal: corte.signal, cache: 'no-cache' }); if (r.ok) return r; } catch (e) { /* sem internet */ } finally { clearTimeout(t); }
  return minha;
}
async function arquivo(req, u) {
  const l = await le(), v = +(u.searchParams.get('v') || 0);
  if (l && v === l.v) { const g = await guardado(u.pathname); if (g) return g; }
  try { const r = await fetch(req); if (r.ok) return r; const g = await guardado(u.pathname); return g || r; } catch (e) { const g = await guardado(u.pathname); if (g) return g; throw e; }
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET' || u.origin !== location.origin || u.pathname.endsWith('/offline.json')) return;
  if (e.request.mode === 'navigate') { if (u.href.split(/[?#]/)[0].replace(/index\.html$/, '') === BASE) e.respondWith(pagina(e.request)); return; }
  e.respondWith(arquivo(e.request, u));
});
