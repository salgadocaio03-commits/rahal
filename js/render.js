// Rahal: desenho pela placa de vídeo (PixiJS 8).
// Camadas do mundo: chão (pedaços) -> sombras (uma camada só) -> objetos e pessoas (ordem por y) -> partículas.
// Por cima da tela: escuridão da noite recortada pelas luzes, cor da hora, gigantes na borda, vinheta.
import * as PIXI from '../vendor/pixi.min.mjs?v=0.3.0';
import { TS, MW, MH, PW, PH, CH, CPX, NCX, NCY, clamp, lerp, silhouette, canvas, hexNum, mixNum } from './core.js?v=0.3.0';
import { SPR } from './sprites.js?v=0.3.0';
import { OBJ, BUCKET, LIGHTS, ROOFS } from './mundo.js?v=0.3.0';
import { PCW, PCH, OX, OY, poseCanvas, quant } from './pessoa.js?v=0.3.0';
import { GIANTS, MINE } from './lugares.js?v=0.3.0';
import { horizonSprites } from './gigantes.js?v=0.3.0';
import { tintAt, darkAt, sunAt } from './hora.js?v=0.3.0';
import { OPT } from './salvar.js?v=0.3.0';

export const RD = {
  app: null, zoom: 3, zoomTarget: 3, zoomLevels: [4, 3, 2, 1], zoomIdx: 1,
  viewX: 0, viewY: 0, viewW: 0, viewH: 0, sw: 0, sh: 0,
  chunks: new Map(), pending: new Set(), stats: { chunks: 0, objs: 0, shadows: 0 }, shake: 0,
};
const TEX = {}, SIL = {};
let app, world, groundLayer, overview, shadowCont, shadowRT, shadowSpr, objLayer, fxLayer, screenLayer;
let darkRT, darkCont, darkSpr, tintSpr, vigSpr, hazeSpr, glowLayer, lightTex;
let worker, kindsReady = null;
const active = new Map(); // índice do pedaço -> lista de objetos ativos

export async function initRender(el) {
  PIXI.TextureSource.defaultOptions.scaleMode = 'nearest';
  app = new PIXI.Application();
  await app.init({ resizeTo: window, background: 0x0e0a07, antialias: false, autoStart: false, resolution: 1, preference: 'webgl', powerPreference: 'high-performance', sharedTicker: false });
  app.ticker.stop();
  el.appendChild(app.canvas); app.canvas.id = 'jogo';
  RD.app = app;
  for (const k in SPR) { TEX[k] = PIXI.Texture.from(SPR[k]); }
  world = new PIXI.Container();
  groundLayer = new PIXI.Container(); shadowCont = new PIXI.Container(); objLayer = new PIXI.Container(); objLayer.sortableChildren = true;
  glowLayer = new PIXI.Container(); fxLayer = new PIXI.Container();
  screenLayer = new PIXI.Container();
  app.stage.addChild(world, screenLayer);
  // sombra: renderizada numa textura do tamanho da maior vista possível e tingida de marrom
  shadowRT = PIXI.RenderTexture.create({ width: 2048, height: 1280 });
  shadowSpr = new PIXI.Sprite(shadowRT); shadowSpr.tint = 0x3a2414;
  world.addChild(groundLayer, shadowSpr, objLayer, glowLayer, fxLayer);
  // luz: gradiente redondo para recortar a escuridão
  const lc = canvas(128, 128), lg = lc.getContext('2d'), rg = lg.createRadialGradient(64, 64, 0, 64, 64, 64);
  rg.addColorStop(0, 'rgba(255,255,255,1)'); rg.addColorStop(.45, 'rgba(255,255,255,.75)'); rg.addColorStop(1, 'rgba(255,255,255,0)');
  lg.fillStyle = rg; lg.fillRect(0, 0, 128, 128);
  lightTex = PIXI.Texture.from(lc); lightTex.source.scaleMode = 'linear';
  darkCont = new PIXI.Container();
  darkRT = PIXI.RenderTexture.create({ width: 512, height: 320 }); darkRT.source.scaleMode = 'linear';
  darkSpr = new PIXI.Sprite(darkRT); darkSpr.blendMode = 'multiply';
  // névoa de poeira no alto e vinheta (protótipo)
  const vc = canvas(256, 144), vg = vc.getContext('2d');
  const vr = vg.createRadialGradient(128, 72, 144 * .4, 128, 72, 144 * 1.02); vr.addColorStop(0, 'rgba(0,0,0,0)'); vr.addColorStop(1, 'rgba(30,14,4,.5)'); vg.fillStyle = vr; vg.fillRect(0, 0, 256, 144);
  const vt = PIXI.Texture.from(vc); vt.source.scaleMode = 'linear'; vigSpr = new PIXI.Sprite(vt);
  const hc = canvas(4, 128), hg = hc.getContext('2d'), hgr = hg.createLinearGradient(0, 0, 0, 128); hgr.addColorStop(0, 'rgba(244,226,196,1)'); hgr.addColorStop(1, 'rgba(244,226,196,0)'); hg.fillStyle = hgr; hg.fillRect(0, 0, 4, 128);
  const ht = PIXI.Texture.from(hc); ht.source.scaleMode = 'linear'; hazeSpr = new PIXI.Sprite(ht);
  screenLayer.addChild(darkSpr, hazeSpr);
  initGiants();
  screenLayer.addChild(vigSpr);
  // a montanha por cima dos túneis (some quando você entra) e a corrente presa ao pé
  RD.cover = new PIXI.Sprite(TEX.monte); RD.cover.position.set(MINE.x0 * TS, MINE.y0 * TS); RD.cover.zIndex = (MINE.y1 + 1) * TS; objLayer.addChild(RD.cover);
  RD.chainG = new PIXI.Graphics(); objLayer.addChild(RD.chainG);
  // pessoas: sprites próprios (atualizados a cada quadro)
  // chão: trabalhador e visão geral borrada por baixo enquanto o pedaço não chega
  worker = new Worker(new URL('./chao.js?v=0.3.0', import.meta.url), { type: 'module' });
  worker.onmessage = onWorker;
  kindsReady = new Promise(res => { RD._kindsRes = res; });
  worker.postMessage({ type: 'kinds' });
  resize(); addEventListener('resize', resize);
  return kindsReady;
}
export const kinds = () => RD.kindsArr;

const KCOL = ['#e2dbc8', '#cda672', '#8e7458', '#45413c', '#8a857a', '#6e5a4c', '#a8805a', '#b07a4e', '#241c16', '#5c5246'];
function onWorker(e) {
  const m = e.data;
  if (m.type === 'kinds') {
    RD.kindsArr = new Uint8Array(m.buf);
    const c = canvas(MW, MH), g = c.getContext('2d'), id = g.createImageData(MW, MH);
    for (let i = 0; i < MW * MH; i++) { const n = hexNum(KCOL[RD.kindsArr[i]]); id.data[i * 4] = n >> 16; id.data[i * 4 + 1] = n >> 8 & 255; id.data[i * 4 + 2] = n & 255; id.data[i * 4 + 3] = 255; }
    g.putImageData(id, 0, 0);
    const t = PIXI.Texture.from(c); t.source.scaleMode = 'linear';
    overview = new PIXI.Sprite(t); overview.scale.set(TS); groundLayer.addChildAt(overview, 0);
    RD._kindsRes(RD.kindsArr);
  } else if (m.type === 'chunk') {
    const key = m.cy * NCX + m.cx; RD.pending.delete(key);
    const id = new ImageData(new Uint8ClampedArray(m.buf), CPX, CPX);
    createImageBitmap(id).then(bmp => {
      const tex = PIXI.Texture.from(bmp);
      const s = new PIXI.Sprite(tex); s.position.set(m.cx * CPX, m.cy * CPX);
      groundLayer.addChild(s);
      RD.chunks.set(key, { s, tex, cx: m.cx, cy: m.cy });
    });
  }
}

export function resize() {
  RD.sw = innerWidth; RD.sh = innerHeight;
  // zoom em números inteiros (pixel art não borra): bem perto, perto (o do protótipo), médio e longe
  const k = Math.min(RD.sw / 640, RD.sh / 360);
  const snap = v => v >= 1 ? Math.max(1, Math.round(v)) : 1 / Math.round(1 / v);
  const L = [snap(k * 4 / 3), snap(k), snap(k * 2 / 3), snap(k / 3)];
  for (let i = 1; i < 4; i++) if (L[i] >= L[i - 1]) L[i] = L[i - 1] > 1 ? L[i - 1] - 1 : L[i - 1] / 2;
  RD.zoomLevels = L; RD.zoomTarget = L[RD.zoomIdx]; RD.zoom = RD.zoomTarget;
  const dw = Math.ceil(RD.sw / 4), dh = Math.ceil(RD.sh / 4);
  darkRT.resize(dw, dh); darkSpr.scale.set(4);
  vigSpr.width = RD.sw; vigSpr.height = RD.sh; hazeSpr.width = RD.sw; hazeSpr.height = RD.sh * .55;
  const need = [Math.ceil(RD.sw / L[3]) + 8, Math.ceil(RD.sh / L[3]) + 8];
  if (need[0] > shadowRT.width || need[1] > shadowRT.height) shadowRT.resize(Math.max(need[0], shadowRT.width), Math.max(need[1], shadowRT.height));
}
export function setZoomIdx(i) { RD.zoomIdx = clamp(i, 0, 3); RD.zoomTarget = RD.zoomLevels[RD.zoomIdx]; }

// ---------- objetos por pedaço ----------
function mkDisplay(o) {
  if (o.kind === 'spr') {
    const s = new PIXI.Sprite(TEX[o.spr]); s.pivot.set(o.ax, o.ay); s.position.set(o.x, o.y); s.zIndex = o.y + (o.z || 0);
    o.d = s; objLayer.addChild(s);
    if (o.cast && OPT.sombras) addShadow(o, o.spr, o.ax, o.ay);
  } else if (o.kind === 'wall') {
    const s = new PIXI.Sprite(); o.d = s; setWallTex(o, false); s.zIndex = o.y; objLayer.addChild(s);
  } else if (o.kind === 'roof') {
    const s = new PIXI.Sprite(TEX[o.spr]); s.position.set(o.left, o.top); s.zIndex = o.y + 1; o.d = s; objLayer.addChild(s);
    if (o.cast && OPT.sombras) {
      // sombra do prédio: um bloco deitado, como no protótipo
      const w = TEX[o.spr].width - 16, key = 'blk' + w;
      if (!SIL[key]) { const c = canvas(w, 60); const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, w, 60); SIL[key] = PIXI.Texture.from(c); }
      const sh = new PIXI.Sprite(SIL[key]); sh.pivot.set(0, 59); o.sh = sh; o.shX = o.left + 8; o.shY = o.y;
      shadowCont.addChild(sh);
    }
  } else if (o.kind === 'tuft') {
    const s = new PIXI.Sprite(TEX['sc' + o.v]); s.pivot.set(12, 19); s.position.set(o.x, o.y); s.zIndex = o.y; o.d = s; objLayer.addChild(s);
  }
}
function setWallTex(o, inside) {
  const v = (o.tx * 3 + o.ty) % 4, key = (o.south && inside ? o.pre + 's' : o.pre) + v, t = TEX[key];
  o.d.texture = t; o.d.pivot.set(0, t.height - 1); o.d.position.set(o.tx * TS - 1, (o.ty + 1) * TS); o.inside = inside;
}
function addShadow(o, spr, ax, ay) {
  if (!SIL[spr]) SIL[spr] = PIXI.Texture.from(silhouette(SPR[spr]));
  const s = new PIXI.Sprite(SIL[spr]); s.pivot.set(ax, ay); o.sh = s; shadowCont.addChild(s);
}
function dropDisplay(o) {
  if (o.d) { o.d.destroy(); o.d = null; }
  if (o.sh) { o.sh.destroy(); o.sh = null; }
}
function updateActive() {
  const m = 420; // margem: coisas altas e sombras compridas entram antes
  const cx0 = clamp(Math.floor((RD.viewX - m) / CPX), 0, NCX - 1), cx1 = clamp(Math.floor((RD.viewX + RD.viewW + m) / CPX), 0, NCX - 1);
  const cy0 = clamp(Math.floor((RD.viewY - 120) / CPX), 0, NCY - 1), cy1 = clamp(Math.floor((RD.viewY + RD.viewH + m) / CPX), 0, NCY - 1);
  const want = new Set();
  for (let cy = cy0; cy <= cy1; cy++) for (let cx = cx0; cx <= cx1; cx++) want.add(cy * NCX + cx);
  for (const [k, list] of active) if (!want.has(k)) { for (const o of list) dropDisplay(o); active.delete(k); }
  for (const k of want) if (!active.has(k)) { const list = BUCKET[k]; for (const o of list) mkDisplay(o); active.set(k, list); }
  // pedaços do chão: pede os da vista (e um em volta), um de cada vez para o trabalhador
  const gx0 = clamp(Math.floor(RD.viewX / CPX) - 1, 0, NCX - 1), gx1 = clamp(Math.floor((RD.viewX + RD.viewW) / CPX) + 1, 0, NCX - 1);
  const gy0 = clamp(Math.floor(RD.viewY / CPX) - 1, 0, NCY - 1), gy1 = clamp(Math.floor((RD.viewY + RD.viewH) / CPX) + 1, 0, NCY - 1);
  const ccx = (RD.viewX + RD.viewW / 2) / CPX, ccy = (RD.viewY + RD.viewH / 2) / CPX;
  let best = null, bd = 1e9;
  for (let cy = gy0; cy <= gy1; cy++) for (let cx = gx0; cx <= gx1; cx++) {
    const k = cy * NCX + cx; if (RD.chunks.has(k) || RD.pending.has(k)) continue;
    const d = Math.hypot(cx + .5 - ccx, cy + .5 - ccy); if (d < bd) { bd = d; best = [cx, cy, k]; }
  }
  if (best && RD.pending.size < 2) { RD.pending.add(best[2]); worker.postMessage({ type: 'chunk', cx: best[0], cy: best[1] }); }
  // solta pedaços de chão longe (guarda até 90)
  if (RD.chunks.size > 90) {
    let far = null, fd = -1;
    for (const [k, c] of RD.chunks) { const d = Math.hypot(c.cx + .5 - ccx, c.cy + .5 - ccy); if (d > fd) { fd = d; far = k; } }
    const c = RD.chunks.get(far); c.s.destroy(); c.tex.destroy(true); RD.chunks.delete(far);
  }
  RD.stats.chunks = RD.chunks.size; RD.stats.active = active.size;
}
// pedaços já pintados (para os testes esperarem o chão)
export const chunkReady = (x, y) => RD.chunks.has(Math.floor(y / CPX) * NCX + Math.floor(x / CPX));

// ---------- pessoas ----------
export function personSprites(e) {
  const s = new PIXI.Sprite(); s.pivot.set(OX, OY); objLayer.addChild(s);
  const sh = new PIXI.Sprite(); sh.pivot.set(OX, OY); shadowCont.addChild(sh);
  e.d = s; e.dsh = sh;
}
const mkPoseTex = (img, sil) => { const a = PIXI.Texture.from(img), b = PIXI.Texture.from(sil); return { img: a, sil: b, destroy() { a.destroy(true); b.destroy(true); } }; };
function drawPersonE(e, T) {
  const q = quant(e, T), v = poseCanvas(q, e.palId, e.pal, mkPoseTex);
  e.d.texture = v.img; e.d.zIndex = e.y;
  e.dsh.texture = v.sil; e.dsh.visible = OPT.sombras;
  // caindo ou deitado: gira em volta dos pés; deitado, o corpo fica centrado no ponto da pessoa
  const la = e.lieA || 0;
  if (la > 0) {
    const sgn = e.lieDir || 1, rot = sgn * la * Math.PI / 2, lie = la > .5;
    e.d.pivot.set(OX, lie ? OY - 28 : OY); e.d.rotation = rot;
    e.d.position.set(Math.round(e.x), Math.round(e.y - (lie ? 4 : 0)));
  } else { e.d.pivot.set(OX, OY); e.d.rotation = 0; e.d.position.set(Math.round(e.x), Math.round(e.y)); }
}

// ---------- gigantes na borda ----------
let GS = [];
function initGiants() {
  const H = horizonSprites();
  const tx = c => { const t = PIXI.Texture.from(c); return t; };
  const haze = tx(H.haze); haze.source.scaleMode = 'linear';
  GS = GIANTS.map(G => {
    const c = new PIXI.Container();
    const hz = new PIXI.Sprite(haze); hz.anchor.set(.5); hz.tint = 0xf0e0c8;
    const base = new PIXI.Sprite(tx(H[G.id])), night = new PIXI.Sprite(tx(H[G.id + 'N']));
    base.anchor.set(.5, 1); night.anchor.set(.5, 1); night.blendMode = 'add';
    hz.width = base.width * 1.5; hz.height = base.height * 1.2; hz.y = -base.height * .45;
    c.addChild(hz, base, night); screenLayer.addChild(c);
    return { G, c, base, night, hz };
  });
}
function updateGiants(camX, camY, nightK, T) {
  const sw = RD.sw, sh = RD.sh, show = OPT.gigantes;
  const a = [.3, .38, .62, .85][RD.zoomIdx] ?? .6;
  for (const g of GS) {
    g.c.visible = show; if (!show) continue;
    const dx = g.G.x * TS - camX, dy = g.G.y * TS - camY, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
    // ponto onde a direção sai da tela (com margem)
    const mx = sw / 2 - 70, my = sh / 2 - 60;
    const t = Math.min(Math.abs(mx / (ux || 1e-6)), Math.abs(my / (uy || 1e-6)));
    const px = sw / 2 + ux * t, py = sh / 2 + uy * t;
    const sc = clamp(sh / 900, .5, 1.3);
    g.c.scale.set(sc); g.c.position.set(Math.round(px), Math.round(py + g.base.height * sc * .45));
    g.c.alpha = a; g.night.alpha = nightK * (.7 + .3 * Math.sin(T * 3 + g.G.x));
    g.base.alpha = 1 - nightK * .55;
  }
}

// ---------- luz e cor ----------
let lightPool = [], glowPool = [];
function updateLights(dark, tint, T) {
  for (const s of lightPool) s.visible = false;
  for (const s of glowPool) s.visible = false;
  // ambiente: a cor da hora escurecida pela noite; as luzes somam por cima e devolvem a cor real
  const tc = OPT.corHora ? tint : 0xffffff, k = 1 - dark * .92;
  const amb = [(tc >> 16) / 255 * k, (tc >> 8 & 255) / 255 * k, (tc & 255) / 255 * k, 1];
  darkSpr.visible = amb[0] < .995 || amb[1] < .995 || amb[2] < .995;
  if (!darkSpr.visible) return;
  if (!(OPT.luz && dark > .01)) { app.renderer.render({ container: darkCont, target: darkRT, clear: true, clearColor: amb }); return; }
  let n = 0, gn = 0; if (RD.dbg) RD.dbg = [];
  const z = RD.zoom, vx = RD.viewX, vy = RD.viewY;
  const place = (x, y, r, c, glow) => {
    const sx = (x - vx) * z / 4, sy = (y - vy) * z / 4, sr = r * z / 4;
    if (sx < -sr || sy < -sr || sx > RD.sw / 4 + sr || sy > RD.sh / 4 + sr) return;
    let s = lightPool[n]; if (!s) { s = new PIXI.Sprite(lightTex); s.anchor.set(.5); s.blendMode = 'add'; darkCont.addChild(s); lightPool.push(s); }
    s.visible = true; s.position.set(sx, sy); s.width = s.height = sr * 2; s.tint = c; s.alpha = Math.min(1, dark * 1.6); n++; if (RD.dbg) RD.dbg.push([Math.round(sx * 4), Math.round(sy * 4), Math.round(sr * 4)]);
    if (glow) { let gs = glowPool[gn]; if (!gs) { gs = new PIXI.Sprite(lightTex); gs.anchor.set(.5); gs.blendMode = 'add'; glowLayer.addChild(gs); glowPool.push(gs); } gs.visible = true; gs.position.set(x, y); gs.width = gs.height = r * 1.6; gs.tint = c; gs.alpha = dark * .55; gn++; }
  };
  for (const L of LIGHTS) {
    let r = L.r;
    if (L.k === 'fogo') r *= .92 + .08 * Math.sin(T * 9 + L.x);
    if (L.k === 'vermelha') { if (Math.sin(T * 3) < .2) continue; }
    place(L.x, L.y, r, L.c, true);
  }
  // o próprio jogador enxerga um pouco em volta (lua lá fora; na mina, o resto de luz que chega)
  if (RD.playerLight) place(RD.playerLight.x, RD.playerLight.y - 20, RD.under > .5 ? 64 : 80, RD.under > .5 ? 0x3a3430 : 0x3a4664, false);
  app.renderer.render({ container: darkCont, target: darkRT, clear: true, clearColor: amb });
}

// ---------- quadro ----------
export function render(st, T) {
  const z = RD.zoom;
  RD.viewW = RD.sw / z; RD.viewH = RD.sh / z;
  let vx = clamp(st.camX - RD.viewW / 2, 0, Math.max(0, PW - RD.viewW)), vy = clamp(st.camY - RD.viewH / 2, 0, Math.max(0, PH - RD.viewH));
  vx = Math.round(vx * z) / z; vy = Math.round(vy * z) / z;
  RD.viewX = vx; RD.viewY = vy;
  // tremida leve da tela quando um golpe acerta (some sozinha)
  const shk = RD.shake > .05 ? RD.shake : 0, ox = shk ? Math.round((Math.random() - .5) * shk * z) : 0, oy = shk ? Math.round((Math.random() - .5) * shk * z) : 0;
  world.scale.set(z); world.position.set(-Math.round(vx * z) + ox, -Math.round(vy * z) + oy);
  updateActive();
  // pessoas
  for (const e of st.people) { if (!e.d) personSprites(e); drawPersonE(e, T); }
  // objetos: transparência dos altos, telhados, paredes por dentro, capim balançando
  const sun = sunAt(st.hour), wind = st.wind;
  let ns = 0;
  for (const list of active.values()) for (const o of list) {
    if (!o.d) continue;
    if (o.kind === 'spr') { o.d.alpha = o.fa; }
    else if (o.kind === 'roof') { o.d.alpha = o.b ? o.b.fa : o.fa; o.d.visible = o.d.alpha > .02; }
    else if (o.kind === 'wall') { const ins = o.b.fa < .5; if (ins !== o.inside) setWallTex(o, ins); }
    else if (o.kind === 'tuft') { const w = Math.sin(T * 2.2 + o.x * .02) * wind * 1.4 + o.bend * 3; o.d.skew.x = Math.atan(Math.round(w * 2) / 16); }
    if (o.sh) {
      ns++;
      if (o.kind === 'roof') { setShadow(o.sh, o.shX, o.shY, sun); o.sh.visible = (o.b ? o.b.fa : o.fa) > .5; }
      else setShadow(o.sh, o.x, o.y, sun);
    }
  }
  for (const e of st.people) {
    if ((e.lieA || 0) > .5) { const s = e.dsh; s.pivot.set(OX, OY - 28); s.rotation = e.d.rotation; s.skew.set(0, 0); s.scale.set(1, 1); s.position.set(Math.round(e.x) + 2, Math.round(e.y) - 1); }
    else { e.dsh.pivot.set(OX, OY); e.dsh.rotation = 0; setShadow(e.dsh, Math.round(e.x), Math.round(e.y), sun); }
  }
  RD.stats.shadows = ns;
  // camada única de sombras
  shadowSpr.visible = OPT.sombras && sun.alpha > .01;
  if (shadowSpr.visible) {
    shadowCont.position.set(-vx, -vy);
    app.renderer.render({ container: shadowCont, target: shadowRT, clear: true });
    shadowSpr.position.set(vx, vy); shadowSpr.alpha = sun.alpha * (1 - (st.under || 0));
  }
  // montanha e corrente
  RD.cover.alpha = 1 - (st.under || 0); RD.cover.visible = RD.cover.alpha > .01;
  drawChain(st.chain);
  // coisas que se mexem (bolas de feno) com sombra redonda
  syncDyn(st.dyn || []);
  // partículas
  syncParticles(st.parts);
  // luz, cor da hora e névoa (debaixo da terra é sempre quase noite)
  const under = st.under || 0;
  RD.under = under;
  const dark = Math.max(darkAt(st.hour), under * .9);
  RD.playerLight = st.player;
  updateLights(dark, under > 0 ? mixNum(tintAt(st.hour), 0xd0c8c0, under) : tintAt(st.hour), T);
  hazeSpr.visible = OPT.poeira && OPT.efx !== 'leve'; hazeSpr.alpha = (.13 + .07 * wind) * (1 - dark) * (1 - under);
  vigSpr.visible = OPT.vinheta && OPT.efx !== 'leve';
  updateGiants(st.camX, st.camY, clamp(dark * 1.6, 0, 1), T);
  for (const g of GS) g.c.alpha *= 1 - under;
  app.renderer.render(app.stage);
}
// corrente: elos de ferro da argola na parede até o tornozelo, caindo um pouco quando está frouxa
function drawChain(c) {
  const g = RD.chainG; g.clear();
  if (!c) { g.visible = false; return; }
  g.visible = true;
  const dx = c.x1 - c.x0, dy = c.y1 - c.y0, d = Math.hypot(dx, dy), n = Math.max(3, Math.ceil(d / 3)), sag = Math.max(0, (c.len - d) * .45);
  g.rect(Math.round(c.x0) - 2, Math.round(c.y0) - 2, 5, 4).fill(0x2a2a2e); g.rect(Math.round(c.x0) - 1, Math.round(c.y0) - 2, 3, 1).fill(0x9a9aa0);
  for (let i = 1; i <= n; i++) {
    const t = i / n, x = Math.round(c.x0 + dx * t), y = Math.round(c.y0 + dy * t + Math.sin(t * Math.PI) * sag);
    g.rect(x, y, 2, 2).fill(i % 2 ? 0x55555c : 0x74747a); g.rect(x, y, 1, 1).fill(0xa8a8ae);
  }
  g.zIndex = Math.max(c.y0, c.y1) + 1;
}
function setShadow(s, x, y, sun) {
  const L = Math.hypot(sun.skx, sun.sky);
  s.position.set(x, y); s.scale.set(1, -L); s.skew.set(Math.atan2(sun.skx, sun.sky), 0);
}

// objetos que se mexem: pool de sprites
const DP = [];
let blobTex = null;
function syncDyn(list) {
  if (!blobTex) { const c = canvas(16, 6), g = c.getContext('2d'); g.fillStyle = '#fff'; g.beginPath(); g.ellipse(8, 3, 8, 3, 0, 0, 6.283); g.fill(); blobTex = PIXI.Texture.from(c); }
  let i = 0;
  for (const d of list) {
    let p = DP[i]; if (!p) { const s = new PIXI.Sprite(); const b = new PIXI.Sprite(blobTex); b.anchor.set(.5); objLayer.addChild(s); shadowCont.addChild(b); p = DP[i] = { s, b }; }
    p.s.visible = p.b.visible = true; p.s.texture = TEX[d.spr]; p.s.pivot.set(d.ax, d.ay); p.s.rotation = d.rot || 0;
    p.s.position.set(Math.round(d.x), Math.round(d.y)); p.s.zIndex = d.sy ?? d.y;
    p.b.position.set(Math.round(d.x) + 3, Math.round(d.sy ?? d.y)); p.b.scale.set(1.2, 1);
    i++;
  }
  for (; i < DP.length; i++) { DP[i].s.visible = false; DP[i].b.visible = false; }
}
// partículas: sprites brancos tingidos, reaproveitados
const PP = [];
function syncParticles(parts) {
  let i = 0;
  for (const q of parts) {
    let s = PP[i]; if (!s) { s = new PIXI.Sprite(PIXI.Texture.WHITE); fxLayer.addChild(s); PP.push(s); }
    s.visible = true; s.tint = q.c; s.alpha = clamp(q.life / q.max * 1.5, 0, 1) * (q.a ?? 1);
    s.position.set(Math.round(q.x), Math.round(q.y));
    if (q.streak) { s.width = q.s === 2 ? 4 : 3; s.height = 1; } else { s.width = q.s; s.height = q.s; }
    i++;
  }
  for (; i < PP.length; i++) PP[i].visible = false;
}
// tela -> mundo e mundo -> tela
export const toScreen = (x, y) => [(x - RD.viewX) * RD.zoom, (y - RD.viewY) * RD.zoom];
export function zoomTick(dt) { RD.zoom = Math.abs(RD.zoom - RD.zoomTarget) < .01 ? RD.zoomTarget : lerp(RD.zoom, RD.zoomTarget, Math.min(1, dt * 10)); }
export { PIXI };
