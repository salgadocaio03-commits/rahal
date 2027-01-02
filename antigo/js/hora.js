// Rahal: hora do dia. 1 segundo de jogo = 1 minuto no mundo (um dia inteiro = 24 minutos).
import { clamp, lerp, mixNum } from './core.js?v=0.4.0';

export const MIN_PER_SEC = 1;
export const hourOf = t => ((t / 60) % 24 + 24) % 24;
export const dayOf = t => Math.floor(t / 1440) + 1;

// cor que multiplica a tela: amanhecer rosado, meio-dia branco, entardecer dourado, noite azul
const TINT = [[0, 0x56669e], [4.6, 0x5e6aa2], [5.4, 0xc898b0], [6.2, 0xf6c0b4], [7.4, 0xffe6d6], [9, 0xfff6ea], [12, 0xffffff], [15, 0xfff2e0], [16.8, 0xffdca8], [17.9, 0xf8b47a], [18.8, 0xc08088], [19.6, 0x7a72a4], [20.4, 0x56669e], [24, 0x56669e]];
// escuridão por cima (recortada pelas luzes)
const DARK = [[0, .66], [4.4, .64], [5.4, .4], [6.3, .08], [6.8, 0], [18.4, 0], [19.1, .14], [19.8, .42], [20.6, .64], [24, .66]];
function curve(K, h) {
  for (let i = 0; i < K.length - 1; i++) if (h >= K[i][0] && h <= K[i + 1][0]) return [i, (h - K[i][0]) / (K[i + 1][0] - K[i][0])];
  return [K.length - 2, 1];
}
export function tintAt(h) { const [i, t] = curve(TINT, h); return mixNum(TINT[i][1], TINT[i + 1][1], t); }
export function darkAt(h) { const [i, t] = curve(DARK, h); return lerp(DARK[i][1], DARK[i + 1][1], t); }
// sombra: sol nasce no leste (sombra para oeste), se põe no oeste (sombra para leste); comprida de manhã e à tarde
export function sunAt(h) {
  const s = clamp((h - 12) / 6, -1.25, 1.25);
  const day = clamp(Math.min(h - 5.6, 18.9 - h) / 1.1, 0, 1);
  return { skx: s * .78, sky: .22 + Math.abs(s) * .3, alpha: .34 * day };
}
// textos para o relógio da ficha (sem números na tela durante o jogo)
export function periodName(h) {
  if (h < 5) return 'madrugada'; if (h < 7) return 'amanhecer'; if (h < 11) return 'manhã'; if (h < 14) return 'meio-dia';
  if (h < 17) return 'tarde'; if (h < 19) return 'entardecer'; if (h < 22) return 'noite'; return 'noite alta';
}
