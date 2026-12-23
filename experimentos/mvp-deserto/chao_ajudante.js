// Rahal, mini teste: o ajudante que pinta o chão ao lado do jogo. Recebe um pedaço por vez e devolve os pontos prontos.
import { CH, criaPintor } from './chao.js?v=63';
let P = null;
onmessage = ({ data: m }) => {
  if (m.dados) { P = criaPintor(m.dados); return; }
  if (m.papel) { const d = P.papel(...m.papel); postMessage({ papel: d }, [d.buffer]); return; }
  const J = m.J; J.d = new Uint8ClampedArray(CH * CH * 4);
  while (J.py < CH) P.linha(J);
  postMessage({ k: m.k, d: J.d }, [J.d.buffer]);
};
