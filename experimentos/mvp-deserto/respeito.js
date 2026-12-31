// Rahal, mini jogo: o mundo nota que você ficou forte. O bandido comum de estrada olha duas vezes antes de vir: uns abrem
// caminho, outros correm. Conta quem você já derrubou (G.resp.n), a fama que os outros enxergam e o que você leva no corpo.
// De máscara, ferido, exausto ou carregando alguém, ninguém tem medo de você. Em bando grande eles criam coragem, e chefe,
// rival, soldado e cobrador nunca desistem. Ninguém fica mais forte nem mais fraco por causa disto, e nada aparece escrito.
const FALA = {
  olha: ['...', 'Espera. Olha quem é.', 'Não. Esse aí, não.', 'Essa cara eu conheço.', 'Baixa isso. Baixa.'],
  abre: ['Passa. Pode passar.', 'A gente não viu nada.', 'Estrada livre, andarilho.', 'Hoje eu estou de folga.'],
  corre: ['Eu não ganho para isso!', 'Corre! Corre!', 'Fica com a estrada!', 'Eu tenho mãe!'],
  coragem: ['Está mancando. Agora!', 'Olha o estado dele. Pega!', 'Não é tudo isso, não.'],
};

export function criaRespeito(C) {
  const { G, eu, R, dist, bandidos, balao, angDe, dirDe } = C;
  const comeca = d => { G.resp = { n: Math.max(0, +(d && d.n) || 0) }; for (const b of bandidos) b.medo = b.coragem = null; };
  const um = l => l[R() * l.length | 0];

  // o que os outros enxergam em você, de 0 a 1
  const inteiro = () => !C.mascara() && !eu.caido && !eu.carrega && eu.vida >= 0.5 && !(eu.sangra > 0.3) && eu.fol > 0.15 && Math.max(0, ...Object.values(eu.ferida || {}).filter(Number.isFinite)) < 0.4 && Math.max(eu.need.sono, eu.need.fome, eu.need.sede) < 0.85;
  function presenca() {
    const c = eu.corpo, a = c.eq.arma1 ? Math.min(1, Math.max(0, (C.arma().dano - 0.08) / 0.2) + (c.eq.arma1.rar || 0) * 0.15) : 0;
    const d = Math.min(1, ['cabeca', 'tronco', 'pernas', 'pes'].reduce((s, k) => s + C.defesa(k), 0) / 0.7);
    const f = Math.max(0, Math.min(1, Math.max(G.fama('ferrugem'), G.fama('moradores'), G.fama('guilda'), -G.fama('bandidos')) / 0.8));
    return Math.min(1, G.resp.n / 45) * 0.45 + f * 0.25 + (a * 0.6 + d * 0.4) * 0.3;
  }
  const forca = () => (inteiro() ? presenca() : 0);
  const conhecido = () => forca() >= 0.55;   // as pessoas da cidade comentam

  // quem pode ter medo: o bandido comum, solto na estrada
  const comum = b => b.inimigo && !b.fera && (!b.grupo || b.grupo === 'estrada') && !b.chefe && !b.boss && !b.cacado && !b.procurado && !b.papel && !b.cobra && !b.reforco && !b.vigia && !b.arena && !b.cativo && !b.rendido && !b.ajuda && !b.irritado && !C.doPortao(b);
  const doLado = (b, r) => bandidos.filter(o => o !== b && !o.caido && !o.oculto && !o.apagado && !!o.sub === !!b.sub && dist(o, b) < r && !C.amistoso(o));
  function chance(b) {
    const v = forca(); if (v < 0.5) return 0;
    const l = doLado(b, 900); if (l.some(o => !comum(o)) || l.length >= 3) return 0;   // com o chefe por perto, ou em quatro, ninguém foge
    return Math.min(0.92, (v - 0.4) * 2) * (l.length === 2 ? 0.6 : 1);
  }
  function decide(b) {   // o grupo inteiro resolve junto
    const l = [b, ...doLado(b, 700).filter(comum)], medo = R() < chance(b); let falou = false;
    for (const o of l) {
      if (!medo) { o.coragem = G.t + 90; continue; }
      const corre = o.assalta !== undefined && o.assalta !== null || R() < 0.45;   // quem estava roubando uma caravana larga e some
      Object.assign(o, { medo: { t: 0, corre, pausa: 0.9 + R() * 0.9, vida: o.vida, disse: 0 }, ia: 'ronda', viu: 0, alvoLuta: null, bloqueando: false, alvo: null, dorme: false });
      if (!falou && C.naTela(o)) { falou = true; balao(o, um(FALA.olha), 1.8, 0); }
    }
    return medo;
  }
  const toma = (b, diz) => { b.medo = null; b.coragem = G.t + 90; b.ia = 'luta'; b.viu = 1.2; if (diz && C.naTela(b)) balao(b, um(FALA.coragem), 2.2, 0); };

  // manda no bandido enquanto ele está com medo (true: já cuidei dele neste passo)
  function cuida(b, dt) {
    const d = dist(b, eu), m = b.medo;
    if (!m) {
      if (G.t < (b.coragem || 0) || b.raiva > G.t || d > 520 || b.fraco || b.ia === 'foge' || b.ia === 'volta' || b.estado !== 'livre' || eu.caido || G.evento || !!b.sub !== !!eu.sub || !comum(b) || !C.naTela(b) || C.amistoso(b)) return false;
      if (b.ia === 'luta' ? b.alvoLuta && !C.nosso(b.alvoLuta) : b.dorme || eu.agachado || eu.furtivo > 0 || ((eu.x - b.x) * Math.sin(b.ang) + (eu.y - b.y) * 1.6 * Math.cos(b.ang)) / Math.max(d, 1) < -0.1) return false;   // ele precisa te ver
      if (!decide(b)) return false;
      return cuida(b, dt);
    }
    if (b.vida < m.vida - 0.03 || b.raiva > G.t || !comum(b)) { toma(b); return false; }   // apanhou assim mesmo: agora briga
    if (!inteiro() && !eu.caido && d < 480) { toma(b, true); return false; }   // te viu fraquejar
    if (d > 1050 || eu.caido) { Object.assign(b, { medo: null, coragem: G.t + 25, ia: 'volta', cansou: G.t + 45 }); return false; }
    if (b.estado !== 'livre') { C.move(b, dt); return true; }
    m.t += dt; b.bloqueando = false;
    const ux = (b.x - eu.x) / Math.max(d, 1), uy = (b.y - eu.y) / Math.max(d, 1), olha = () => { b.ang = angDe(-ux, -uy); b.dir = dirDe(b.ang); };
    if (m.t < m.pausa) { C.anda(b, 0, 0, dt); olha(); }
    else {
      if (!m.disse) { m.disse = 1; if (m.corre) b.ia = 'foge'; if (!bandidos.some(o => o !== b && o.medo && o.medo.disse && dist(o, b) < 700)) balao(b, um(m.corre ? FALA.corre : FALA.abre), 2.4, 0); }
      if (m.corre) C.anda(b, ux * 205, uy * 160, dt);
      else {   // sai do seu caminho, de lado, sem dar as costas
        const v = Math.hypot(eu.vx, eu.vy), lado = v > 20 ? Math.sign(eu.vx * (b.y - eu.y) - eu.vy * (b.x - eu.x)) || 1 : 0, k = d < 330 ? 92 : 0;
        const fx = v > 20 ? -eu.vy / v * lado + ux * 0.5 : ux, fy = v > 20 ? eu.vx / v * lado + uy * 0.5 : uy, n = Math.hypot(fx, fy) || 1;
        C.anda(b, fx / n * k, fy / n * k * 0.78, dt, false); olha();
      }
    }
    C.move(b, dt); return true;
  }
  function caiu(o, por) {
    if (!o.inimigo || o.fera || o.arena || !C.nosso(por)) return;
    G.resp.n = Math.min(400, G.resp.n + (o.boss || o.chefe ? 6 : o.cacado || o.procurado || o.papel === 'marcado' ? 3 : 1) * (por === eu ? 1 : 0.5)); o.medo = null;
  }
  return { comeca, dados: () => ({ ...G.resp }), forca, presenca, inteiro, conhecido, comum, chance, decide, cuida, caiu };
}
