// Rahal: trabalhador que pinta o chão fora da linha principal (o jogo não engasga ao abrir pedaços novos).
import { paintChunk, tileKinds } from './terreno.js?v=0.4.0';

self.onmessage = e => {
  const m = e.data;
  if (m.type === 'chunk') {
    const px = paintChunk(m.cx, m.cy);
    self.postMessage({ type: 'chunk', cx: m.cx, cy: m.cy, buf: px.buffer }, [px.buffer]);
  } else if (m.type === 'kinds') {
    const k = tileKinds();
    self.postMessage({ type: 'kinds', buf: k.buffer }, [k.buffer]);
  }
};
