"""Estresse: um minuto de teclas e botões aleatórios (teclado e controle misturados), abrindo e fechando menus,
mapa e mirante. No fim o jogo precisa voltar ao normal com Esc/B, sem erro no console e sem o jogador preso."""
import sys, json, os, random; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
random.seed(7)
g = Jogo(960, 540, pad=True)
g.ev('__dev.newGame(1)'); g.chao()
TECLAS = ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'ShiftLeft', 'ControlLeft', 'KeyE', 'KeyX', 'KeyZ', 'KeyM', 'Escape', 'Enter', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space', 'Tab', 'KeyJ', 'KeyK', 'KeyL', 'KeyQ', 'KeyF']
BOTOES = list(BOT.keys())
modos = set(); t = 0
import time
fim = time.time() + 60
while time.time() < fim:
    r = random.random()
    if r < .45: g.tecla(random.choice(TECLAS), random.uniform(.03, .5))
    elif r < .8: pad_botao(g, random.choice(BOTOES), random.uniform(.03, .4))
    else: pad_eixo(g, random.uniform(-1, 1), random.uniform(-1, 1)); g.espera(random.uniform(.1, .6)); pad_eixo(g, 0, 0)
    modos.add(g.ev('__dev.mode()'))
    # de vez em quando pula para um lugar com coisas (mirante, posto, cisterna)
    if random.random() < .04: g.ev('([x,y]) => __dev.tp(x,y)', random.choice([[228, 85.2], [152.5, 140.1], [298, 181], [160, 142], [43.5, 80.3], [44, 79], [14, 26], [30.5, 47], [10.5, 46]]))
print('telas visitadas:', sorted(modos))
print('luta:', g.ev('__dev.CNT'))
# se apagou numa briga, espera acordar
for _ in range(60):
    if not g.ev('__dev.P.ko'): break
    g.espera(.25)
# volta ao normal
for _ in range(8):
    if g.ev('__dev.mode()') == 'jogo' and g.ev('__dev.MENU.stack.length') == 0: break
    if g.ev('__dev.mode()') == 'titulo': g.ev('__dev.newGame(1)'); break
    pad_botao(g, 'b'); g.espera(.2)
ok = g.ev('__dev.mode()') == 'jogo' and g.ev('__dev.MENU.stack.length') == 0
x0 = g.ev('__dev.P.x'); g.segura('KeyD', True); g.espera(.6); g.segura('KeyD', False); g.segura('KeyA', True); g.espera(.6); g.segura('KeyA', False)
mexe = g.ev('__dev.P.x') != x0 or g.ev('__dev.P.y') != 0
print('voltou ao jogo com B:', ok, '| ainda anda:', mexe)
print(json.dumps(g.stats()))
g.foto('estresse_fim')
e = sem_erros(g); print('ERROS:', len(e), e[:5])
g.fecha()
sys.exit(0 if (ok and mexe and not e) else 1)
