# A luz que para nas paredes e faz sombra (luz.js, "Sombras do fogo"). Uso: teste_luz.py PORTA [opcao|mundo|parede|sombra|dia|base|peso]
import sys
from playwright.sync_api import sync_playwright
import regioes_teste as R
A = sys.argv[1:]; PORTA = A[0] if A else '8044'; P = A[1:] or ['opcao', 'mundo', 'parede', 'sombra', 'dia', 'base', 'peso']; ok = R.ok
AJ = """() => { window.LZ = m.LUZ;
  window.claro = (f, x, y) => { const c = f.m.getContext('2d'), a = Math.round((x - f.x) / 4 + f.meio), b = Math.round((y - f.y) / 4 + f.meio); return a < 0 || b < 0 || a >= f.m.width || b >= f.m.height ? 0 : c.getImageData(a, b, 1, 1).data[3]; };
  window.noite = (h = 23) => { G.min = h * 60; G.tormenta = null; G.torm = 0; G.evento = null; };
  window.olha = (x, y, sub) => { pasta(x, y, !!sub); const [w, h] = m.vista(); m.cam.x = x - w / 2; m.cam.y = y - h / 2 - 40; };
  window.luz = (v) => { m.OPC.luzviva = v; m.desenha(); const c = document.querySelector('canvas'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let t = 0; for (let i = 0; i < d.length; i += 404) t += d[i] + d[i + 1] + d[i + 2]; return t; }; }"""
with sync_playwright() as p:
    j = R.Jogo(p, PORTA); e = j.e; e(AJ); e("() => { m.pausaTeste = true; }")
    if 'opcao' in P:
        ok(e("m.OPC.luzviva") is True, 'vem ligada')
        r = e("""() => { limpa(); G.modo = 'jogo'; return 1; }"""); j.pg.keyboard.press('Escape'); j.pg.wait_for_timeout(200); e("m.pausaTeste = false"); j.pg.keyboard.press('Escape'); j.pg.wait_for_timeout(400)
        ok(j.escolhe('Opções'), 'abre as Opções'); l = j.op(); ok('Sombras do fogo' in l, 'o botão está lá')
        r = e("""() => { const o = () => G.menu.opcoes.find(o => o.txt === 'Sombras do fogo'); o().f(); const a = m.OPC.luzviva, s = JSON.parse(localStorage.getItem('rahal-mvp-opcoes')).luzviva, i = o().info; o().f(); return [a, s, i, m.OPC.luzviva, o().info]; }"""); ok(r == [False, False, 'desligado', True, 'ligado'], f'liga, desliga e fica guardado {r}')
        r = e("() => { const l = [...document.querySelectorAll('*')].filter(x => x.children.length === 0 && x.textContent === 'Voltar' && x.offsetParent), q = l.at(-1); const b = q.getBoundingClientRect(); return [b.bottom | 0, innerHeight]; }"); ok(r[0] <= r[1], f'a lista cabe na tela {r}')
        e("() => { limpa(); m.pausaTeste = true; }")
    if 'mundo' in P:   # toda luz fixa do mapa clareia o chão em volta: nenhuma ficou engolida por uma parede
        r = e("""() => { noite(); const mau = []; let n = 0; const guarda = m.M.coisas.slice(); m.M.coisas.length = 0; m.M.coisas.push(...new Set([...guarda, ...m.M.terras.todas])); LZ.passo(); for (const c of [...m.M.lampioes.map(c => ({ x: c.x + (c.dl ? c.dl[0] : 29), y: c.y + (c.dl ? c.dl[1] : -126), h: c.dl ? -c.dl[1] : 126, r: c.raioLuz || 230 })), ...m.M.fogos.map(f => ({ x: f.x, y: f.y - 30, h: 30, r: f.r || 320 }))]) {
          const f = LZ.forma(c, c.y > 110000), d = f.m.getContext('2d').getImageData(0, 0, f.m.width, f.m.height).data; let t = 0; for (let i = 3; i < d.length; i += 4) t += d[i] > 128; const k = t / (Math.PI * (c.r / 4) ** 2); n++; if (k < 0.2) mau.push([c.x | 0, c.y | 0, +k.toFixed(2)]); } m.M.coisas.length = 0; m.M.coisas.push(...guarda); return [n, mau.length, mau.slice(0, 25)]; }""")
        ok(r[1] == 0, f'{r[0]} luzes fixas clareiam o chão {r[2]}')
    if 'parede' in P:
        r = e("""() => { noite(); const l = m.M.coisas.filter(c => c.nome === 'muro_barro' && !c.sub).slice(3, 9); return l.map(c => { const f = LZ.forma({ x: c.x, y: c.y + 60, h: 0, r: 300 }, false), g = LZ.forma({ x: c.x, y: c.y - 60, h: 0, r: 300 }, false), a = LZ.caixas(c.x, c.y, 60)[0];
          return [claro(f, c.x, c.y + 90) > 128, claro(f, c.x, a[1] - 150) < 128 || a[4] > 140, claro(g, c.x, a[3] - a[4] - 30) > 128, claro(g, c.x, a[3] + 60) < 128]; }); }"""); ok(r and all(all(x) for x in r), f'o muro segura a luz dos dois lados {r[:2]}')
        r = e("""() => { const f = LZ.forma({ x: 34330, y: 132060, h: 0, r: 420 }, true); return [claro(f, 34330, 131900) > 128, claro(f, 34330 + 300, 132060 + 60) < 128]; }"""); ok(all(r), f'no túnel a rocha segura a luz {r}')
    if 'sombra' in P:
        e("() => { noite(); const f = m.M.fogos.find(f => Math.hypot(f.x - m.bandidos[0].x, f.y - m.bandidos[0].y) < 900); olha(f.x - 110, f.y + 110); window.FF = f; }"); j.pg.wait_for_timeout(1500)
        r = e("() => { const px = () => { const c = document.querySelector('canvas'), k = c.width / m.vista()[0], d = c.getContext('2d').getImageData(Math.round((eu.x - 40 - m.cam.x) * k), Math.round((eu.y + 22 - m.cam.y) * k), 24, 16).data; let t = 0; for (let i = 0; i < d.length; i += 4) t += d[i] + d[i + 1] + d[i + 2]; return t / (d.length / 4); }; m.OPC.luzviva = false; m.desenha(); const a = px(); m.OPC.luzviva = true; m.desenha(); return [a | 0, px() | 0]; }"); ok(r[1] < r[0] - 8, f'quem está perto do fogo faz sombra para o outro lado {r}')
    if 'dia' in P:
        r = e("() => { noite(12); olha(FF ? FF.x : 9900, FF ? FF.y + 100 : 5300); G.t = 5; const n = LZ.contas(); const a = luz(false), b = luz(true); return [Math.abs(a - b) / a, LZ.contas() - n]; }" .replace('FF ?', 'window.FF ?')); ok(r[0] < 0.01 and r[1] == 0, f'de dia nada muda nem é calculado {r}')
    if 'base' in P:
        r = e("""async () => { noite(); const x = 14000, y = 21500; pasta(x, y); await Promise.all(['marco', 'muro'].map(m.BAS.carrega)); G.base.b = { x, y, dia: G.dia, pecas: [['marco', -500, 300], ['muro', 0, 250]].map(([t, a, b]) => ({ t, g: 0, x: x + a, y: y + b, obra: 0 })) }; await m.BAS.monta();
          const f = LZ.forma({ x, y: y + 160, h: 0, r: 300 }, false); return [claro(f, x, y + 120) > 128, claro(f, x, y + 330) < 128]; }"""); ok(all(r), f'o muro da base segura a luz da fogueira {r}')
    if 'peso' in P:
        for n, x, y, s in (('acampamento', 9870, 5370, 'false'), ('portal', 16300, 7600, 'false'), ('loja', 31680, 136080, 'true')):
            e(f"() => {{ noite(); olha({x}, {y}, {s}); da('lampiao'); eu.corpo.lampiaoAceso = true; }}")
            for _ in range(12): e("m.desenha()"); j.pg.wait_for_timeout(120)
            r = e("() => { const t0 = v => { m.OPC.luzviva = v; for (let i = 0; i < 6; i++) m.desenha(); const t = performance.now(); for (let i = 0; i < 40; i++) { eu.x += (i & 1) ? 5 : -5; m.desenha(); } return (performance.now() - t) / 40; }; return [t0(false), t0(true)]; }"); ok(r[1] < 33, f'{n}, andando com o lampião: {r[0]:.1f} -> {r[1]:.1f} ms por quadro')
    ok(not j.erros, f'sem erros {j.erros[:2]}'); R.LINHA('FALHAS:', R.falhas); j.b.close(); sys.exit(R.falhas > 0)
