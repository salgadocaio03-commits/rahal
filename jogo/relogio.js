// O relógio do mundo. Um dia dura 31 minutos de verdade: o dia claro (7h às 18h) passa mais devagar, em 18 minutos;
// entardecer, noite e amanhecer ficam a 1 segundo por minuto do mundo, em 13. Fome, sede, sono, sangue e cansaço não
// olham para cá: seguem o tempo de verdade. O que anda pelo mapa conforme a hora (patrulha, caravana, comboio) usa
// `segundos`, para continuar no mesmo passo de sempre; tempestade e chuva usam `soma`, para durar o mesmo que antes.
export const CLARO = [7 * 60, 18 * 60], DURA = 18 * 60, DIA_S = 1440 - (CLARO[1] - CLARO[0]) + DURA;   // minutos do mundo; segundos de verdade
const FATOR = DURA / (CLARO[1] - CLARO[0]), SOBRA = DURA - (CLARO[1] - CLARO[0]);
// quantos minutos do mundo passam num segundo, a esta altura do dia
export const ritmo = min => (min >= CLARO[0] && min < CLARO[1] ? 1 / FATOR : 1);
// minuto do mundo (contado desde o primeiro dia) -> segundos de verdade, e a volta
export function segundos(t) {
  const d = Math.floor(t / 1440), m = t - d * 1440;
  return d * DIA_S + (m <= CLARO[0] ? m : m < CLARO[1] ? CLARO[0] + (m - CLARO[0]) * FATOR : m + SOBRA);
}
export function minutos(s) {
  const d = Math.floor(s / DIA_S), r = s - d * DIA_S;
  return d * 1440 + (r <= CLARO[0] ? r : r < CLARO[0] + DURA ? CLARO[0] + (r - CLARO[0]) / FATOR : r - SOBRA);
}
export const soma = (t, s) => minutos(segundos(t) + s);   // a hora do mundo daqui a tantos segundos
