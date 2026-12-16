"""Mede quanto tempo o código do jogo gasta por quadro (lógica e montar o quadro), longe da placa de vídeo."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
for w, h in ((640, 360), (1920, 1080)):
    g = Jogo(w, h)
    g.ev('__dev.newGame(1)'); g.ev('__dev.tp(156,142)'); g.ev('__dev.setHour(21)'); g.chao(); g.espera(.5)
    lg, dr = [], []
    for i in range(40):
        s = g.stats(); lg.append(s['logicMs']); dr.append(s['drawMs']); g.espera(.05)
    g.ev('__dev.frameTimes.length = 0'); g.espera(2); ft = g.ev('__dev.frameTimes.slice()')
    print('%dx%d: %.1f fps | lógica %.2f ms | montar o quadro %.2f ms' % (w, h, 1000 / (sum(ft) / len(ft)), sum(lg) / len(lg), sum(dr) / len(dr)))
    g.fecha()
