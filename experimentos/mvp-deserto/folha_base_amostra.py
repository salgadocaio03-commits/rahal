"""As duas folhas do plano da base e a conta dos custos. Uso: python3 folha_base_amostra.py PECAS CENAS SAIDA   (só a conta: sem argumentos)"""
import sys, os, base64
V = dict(lenha=1, trapo=2, lona=14, pedra=2, barro=2, madeira=20, chapa=18, sucata=2, sal=4, ferro=5, lampiao=14)
KG = dict(lenha=.8, trapo=.1, lona=1.5, pedra=1.8, barro=1.5, madeira=4, chapa=3, sucata=.4, sal=1.5, ferro=2.5, lampiao=.8)
NOME = dict(lenha=('lenha', 'lenhas'), trapo=('trapo', 'trapos'), lona=('lona', 'lonas'), pedra=('pedra', 'pedras'), barro=('barro', 'barros'), madeira=('madeira', 'madeiras'), chapa=('chapa', 'chapas'), sucata=('sucata', 'sucatas'), sal=('sal', 'sais'), ferro=('ferro', 'ferros'), lampiao=('lampião', 'lampiões'))
PECA = dict(estaca=dict(lenha=2, trapo=1), tenda=dict(lona=2, lenha=4), fogueira=dict(pedra=4, lenha=3), bau=dict(madeira=1, sucata=4), cocho=dict(lenha=4, barro=4), casa=dict(barro=30, pedra=12, madeira=4, lenha=8), talha=dict(barro=8, pedra=2), cerca=dict(lenha=3),
            bancada=dict(madeira=2, chapa=1, ferro=2, sucata=6), forno=dict(barro=16, pedra=12), poco=dict(pedra=24, madeira=2), horta=dict(barro=10, lenha=2), curtume=dict(madeira=1, lenha=6, sal=4), salga=dict(lenha=4, sal=6),
            muro=dict(barro=6, pedra=3), portao=dict(madeira=4, chapa=2, barro=8), torre=dict(madeira=4, lenha=10, lona=1), banca=dict(madeira=2, lona=1, lenha=4), lampiao=dict(madeira=1, lampiao=1))
FASE = [('Acampamento', dict(estaca=1, tenda=1, fogueira=1, bau=1, cocho=1), 24, 'martelo'), ('Casa', dict(casa=1, talha=1, cerca=7), 0, ''), ('Oficina', dict(bancada=1, forno=1, poco=1, horta=1, curtume=1, salga=1), 150, 'poceiro'), ('Posto', dict(casa=1, muro=25, portao=1, torre=1, banca=1, lampiao=2), 0, '')]
def soma(pecas):
    t = {}
    for p, n in pecas.items():
        for m, q in PECA[p].items(): t[m] = t.get(m, 0) + q * n
    return dict(sorted(t.items(), key=lambda a: -a[1]))
diz = t = lambda t: ', '.join(f'{q} {NOME[m][q > 1]}' for m, q in t.items())
CONTA = []
for n, p, c, q in FASE:
    t = soma(p); CONTA.append((n, t, c, sum(V[m] * k for m, k in t.items()))); print(f'{n}: {diz(t)} | comprando tudo {CONTA[-1][3]} + {c} {q} | {sum(KG[m] * k for m, k in t.items()):.0f} kg')
if len(sys.argv) < 4: sys.exit()
from playwright.sync_api import sync_playwright
P, C, S = sys.argv[1:4]
im = lambda a: 'data:image/png;base64,' + base64.b64encode(open(a, 'rb').read()).decode()
fonte = lambda f: 'data:font/woff2;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'fonts', f), 'rb').read()).decode()
CSS = f"""@font-face{{font-family:Cinzel;src:url({fonte('cinzel-latin.woff2')})}}@font-face{{font-family:A;src:url({fonte('alegreya-sans-latin-medium.woff2')})}}
*{{box-sizing:border-box;margin:0}}body{{background:#1a100a;color:#f0e0bc;font:26px A;width:1920px}}h2,h3{{font-family:Cinzel;color:#f4c65a;font-weight:700}}
.cx{{background:#2a1c12;border:4px solid #6e4e2e;box-shadow:0 0 0 2px #140d08}}b.t{{display:inline-block;min-width:38px;text-align:center;background:#f0e6cc;color:#2a1c12;border-radius:6px;padding:1px 9px;font:700 21px A;box-shadow:0 3px 0 #a08a62}}
b.r{{display:inline-block;width:34px;height:34px;line-height:32px;border-radius:50%;text-align:center;font:700 21px/34px A;color:#fff}}.A{{background:#3f8f3f}}.B{{background:#b03a30}}.X{{background:#2f62a8}}.Y{{background:#c08a1c}}b.o{{display:inline-block;background:#4a4038;color:#fff;border-radius:7px;padding:2px 10px;font:700 20px A}}img{{image-rendering:auto;display:block}}"""
DIZ = ['Um canto para dormir, cozinhar, guardar e amarrar o bicho.', 'Paredes, cama boa, baú que tranca, água guardada.', 'O lugar trabalha: aço, comida, couro e água própria.', 'Muro, vigia e banca. A estrada passa a parar em você.']
f = ''.join(f'<div class="cx" style="width:940px;overflow:hidden"><div style="height:560px;overflow:hidden;display:flex;align-items:center"><img src="{im(f"{C}/fase{i + 1}.png")}" style="width:940px"></div><div style="padding:14px 22px 18px;height:196px"><h2 style="font-size:32px">{i + 1}. {n}</h2><p style="margin:2px 0 6px">{DIZ[i]}</p><p style="color:#c8b490;font-size:22px;line-height:1.2">{diz(t)}.<br><span style="color:#f4c65a">Comprando tudo: umas {round((v + c) / 10) * 10} cunhas.</span></p></div></div>' for i, (n, t, c, v) in enumerate(CONTA))
fases = f'<style>{CSS}</style><div style="display:flex;flex-wrap:wrap;gap:12px;padding:14px">{f}</div>'
LISTA = [('forno', 'Forno'), ('bancada', 'Bancada'), ('poco', 'Poço'), ('horta', 'Horta'), ('curtume', 'Curtume'), ('salga', 'Salga')]
abas = ''.join(f'<span style="padding:8px 20px;font:700 23px Cinzel;border:3px solid {"#f4c65a" if a == "Oficina" else "#5a3e24"};background:{"#6e4e2e" if a == "Oficina" else "#1e130b"}">{a}</span>' for a in ('Acampamento', 'Casa', 'Oficina', 'Posto', 'Mudar ou desmontar'))
def quadro(k, n, i):
    falta = k in ('poco',); return f'<div style="width:178px;height:190px;border:3px solid {"#f4c65a" if i == 0 else "#5a3e24"};background:#1e130b;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding:8px;opacity:{.5 if falta else 1}"><img src="{im(f"{P}/{k}.png")}" style="max-width:150px;max-height:128px;margin-bottom:8px;object-fit:contain"><span style="font-size:24px">{n}</span></div>'
painel = f"""<div style="position:relative;width:1920px;height:1080px;overflow:hidden"><img src="{im(C + '/encaixe.png')}" style="width:1920px;filter:brightness(.42)"><div class="cx" style="position:absolute;left:250px;top:120px;width:1420px;padding:26px 30px">
<div style="display:flex;gap:10px;align-items:center;margin-bottom:22px">{abas}<span style="margin-left:auto;color:#c8b490"><b class="o">LB</b> <b class="o">RB</b> ou <b class="t">Q</b> <b class="t">E</b></span></div>
<div style="display:flex;gap:26px"><div style="display:flex;flex-wrap:wrap;gap:12px;width:572px">{''.join(quadro(k, n, i) for i, (k, n) in enumerate(LISTA))}</div>
<div style="flex:1"><h2 style="font-size:36px">Forno</h2><p style="margin:8px 0 18px;line-height:1.3">Barro e pedra, com a boca virada para você. Três ferros e duas lenhas viram uma barra de aço. Também assa pão e carne.</p>
<p style="font-size:28px;line-height:1.5">Barro <b style="color:#9fd07e">16 de 16</b> &nbsp; Pedra <b style="color:#9fd07e">12 de 12</b></p><p style="color:#c8b490;margin-top:8px">Umas quatro horas de trabalho.</p>
<p style="color:#c8b490;margin-top:26px;font-size:23px">O que está apagado (o poço) ainda não dá: falta material, ou o chão ali é seco. A lista diz o motivo.</p></div></div>
<p style="margin-top:22px;border-top:2px solid #5a3e24;padding-top:16px"><b class="r A">A</b> ou <b class="t">Enter</b> pega a peça &nbsp;&nbsp;&nbsp; <b class="r B">B</b> ou <b class="t">Esc</b> fecha</p></div>
<h2 class="cx" style="position:absolute;left:30px;top:24px;padding:8px 22px;font-size:32px">1. Escolher a peça</h2></div>"""
# a sombra: verde onde cabe, vermelha onde não cabe. O pé fica no cruzamento da malha.
def fantasma(x, y, ok):
    cor = '120,200,90' if ok else '214,70,50'; malha = ''.join(f'<i style="position:absolute;left:{x + i * 80 - 3}px;top:{y + j * 56 - 3}px;width:6px;height:6px;background:rgba(255,240,200,{max(0, .75 - .13 * (abs(i) + abs(j)))})"></i>' for i in range(-5, 6) for j in range(-4, 5)) if ok else ''
    filtro = 'opacity(.72) drop-shadow(0 0 5px rgb(150,230,110))' if ok else 'opacity(.6) sepia(1) saturate(5) hue-rotate(-45deg)'
    return f'{malha}<div style="position:absolute;left:{x - 170}px;top:{y - 100}px;width:340px;height:168px;border:4px dashed rgb({cor});background:rgba({cor},.28)"></div><img src="{im(P + "/forno.png")}" style="position:absolute;left:{x - 260}px;top:{y - 420}px;filter:{filtro}">'
encaixa = f"""<div style="position:relative;width:1920px;height:1080px;overflow:hidden"><img src="{im(C + '/encaixe.png')}" style="width:1920px">{fantasma(1420, 640, True)}
<div class="cx" style="position:absolute;right:30px;top:120px;width:360px;height:330px;overflow:hidden"><div style="position:absolute;left:-560px;top:-390px;width:1920px;height:1080px;transform:scale(.62);transform-origin:760px 560px"><img src="{im(C + '/encaixe.png')}" style="width:1920px">{fantasma(1010, 640, False)}</div><p style="position:absolute;left:0;right:0;bottom:0;background:#2a1c12;padding:6px 14px;font-size:23px">Vermelha: aqui não cabe</p></div>
<h2 class="cx" style="position:absolute;left:30px;top:24px;padding:8px 22px;font-size:32px">2. Encaixar no chão</h2>
<div class="cx" style="position:absolute;left:50%;transform:translateX(-50%);bottom:28px;padding:14px 26px;white-space:nowrap;line-height:1.75"><span style="color:#f4c65a;font-family:Cinzel">Xbox</span> &nbsp; <b class="o">analógico</b> move &nbsp; <b class="r X">X</b> gira &nbsp; <b class="r A">A</b> encaixa &nbsp; <b class="r B">B</b> volta &nbsp; <b class="o">LT</b> <b class="o">RT</b> zoom<br><span style="color:#f4c65a;font-family:Cinzel">Teclado</span> &nbsp; <b class="t">W</b> <b class="t">A</b> <b class="t">S</b> <b class="t">D</b> ou mouse move &nbsp; <b class="t">R</b> gira &nbsp; <b class="t">E</b> ou clique encaixa &nbsp; <b class="t">Esc</b> volta &nbsp; roda do mouse: zoom</div></div>"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    for nome, h in (('fases', fases), ('encaixar', f'<style>{CSS}</style>{painel}<div style="height:14px"></div>{encaixa}')):
        pg.set_content(h); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400); pg.screenshot(path=f'{S}/2026-12-23-base-{nome}.png', full_page=True)
    b.close()
