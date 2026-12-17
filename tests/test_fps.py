"""Quadros por segundo em cada lugar e zoom, com efeitos em Médio e em Leve.
Atenção: aqui o navegador desenha sem placa de vídeo (SwiftShader, tudo no processador), então os números
servem para comparar lugares e efeitos entre si, não para dizer quanto dá no PC do Caio."""
import sys, json, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
g = Jogo()
g.ev('__dev.newGame(1)'); g.chao()
def medir(nome, tx, ty, hora, zoom, efx):
    g.ev('e => { __dev.OPT.efx = e; }', efx)
    g.ev('([x,y]) => __dev.tp(x,y)', [tx, ty]); g.ev('h => __dev.setHour(h)', hora); g.ev('z => __dev.zoom(z)', zoom)
    g.chao(); g.espera(.5); g.ev('__dev.frameTimes.length = 0'); g.espera(3)
    ft = g.ev('__dev.frameTimes.slice()'); ft.sort()
    media = sum(ft) / len(ft); p95 = ft[int(len(ft) * .95)]
    print('%-26s %-5s  %5.1f fps  (pior 5%%: %4.1f ms)' % (nome, efx, 1000 / media, p95))
    return 1000 / media
r = {}
for efx in ('medio', 'leve'):
    r[('posto', efx)] = medir('Posto 7, perto, dia', 156, 142, 12, 1, efx)
    medir('Posto 7, longe, tarde', 158, 142, 17, 3, efx)
    medir('Cisterna, longe, noite', 298, 181, 22, 3, efx)
    medir('Planície, médio, dia', 200, 120, 10, 2, efx)
    medir('Mina, salão dos guardas', 30.5, 47, 12, 1, efx)
    g.ev('__dev.resetGuard()'); medir('Luta com o guarda, perto', 44.6, 80.3, 12, 1, efx)
s = g.stats(); print('pedaços de chão guardados:', s['chunks'], ' partículas:', s['parts'])
e = sem_erros(g); print('ERROS:', e[:5])
g.fecha()
sys.exit(1 if e else 0)
