"""Mede quanto tempo o código do jogo gasta por quadro (lógica e montar o quadro), longe da placa de vídeo."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
# dois lugares: Posto 7 à noite (muitas luzes) e no meio de uma briga com o guarda (poses novas a cada quadro)
for w, h in ((640, 360), (1920, 1080)):
    for nome, tx, ty, hora in (('Posto 7 à noite', 156, 142, 21), ('luta com o guarda', 44.6, 80.3, 12), ('mina, salão', 30.5, 47, 12)):
        g = Jogo(w, h)
        g.ev('__dev.newGame(1)'); g.ev('([x,y]) => __dev.tp(x,y)', [tx, ty]); g.ev('h => __dev.setHour(h)', hora); g.chao(); g.espera(.5)
        lg, dr = [], []
        for i in range(40):
            s = g.stats(); lg.append(s['logicMs']); dr.append(s['drawMs']); g.espera(.05)
            if i % 8 == 0: g.tecla('KeyJ', .04)
        g.ev('__dev.frameTimes.length = 0'); g.espera(2); ft = g.ev('__dev.frameTimes.slice()')
        print('%dx%d, %s: %.1f fps | lógica %.2f ms | montar o quadro %.2f ms' % (w, h, nome, 1000 / (sum(ft) / len(ft)), sum(lg) / len(lg), sum(dr) / len(dr)))
        g.fecha()
