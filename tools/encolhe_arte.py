"""Deixa os desenhos do mini jogo menores para baixar, sem mudar um pixel: quem usa até 256 cores passa a guardar a lista de cores (PNG de paleta).
    python3 tools/encolhe_arte.py [pasta ou arquivos]   (sem nada: experimentos/mvp-deserto/arte)   Rode depois de desenhar qualquer folha nova.
Só troca o arquivo quando ele fica menor e quando, aberto de novo, cada ponto visível é igual ao de antes."""
import io, os, sys, glob
from multiprocessing import Pool
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

def um(f):
    antes = os.path.getsize(f); im = Image.open(f)
    if im.mode == 'P' or im.format != 'PNG' or getattr(im, 'n_frames', 1) > 1: return f, antes, antes, 'já'
    a = np.array(im.convert('RGBA')); a[a[..., 3] == 0] = 0   # ponto invisível não tem cor
    v = a.view('<u4')[..., 0]; cores = np.unique(v)
    if len(cores) > 256: return f, antes, antes, 'muitas cores'
    cores = cores[np.argsort(cores >> 24, kind='stable')]; ordem = np.argsort(cores); idx = ordem[np.searchsorted(cores[ordem], v)].astype(np.uint8)   # as transparentes primeiro: a lista de transparência fica curta
    rgba = cores.view(np.uint8).reshape(-1, 4); p = Image.fromarray(idx, 'P'); p.putpalette(rgba[:, :3].tobytes()); b = io.BytesIO()
    kw = {} if (rgba[:, 3] == 255).all() else {'transparency': bytes(rgba[:, 3])}
    p.save(b, 'PNG', optimize=True, bits=8 if len(cores) > 16 else 4 if len(cores) > 4 else 2 if len(cores) > 2 else 1, **kw)
    c = np.array(Image.open(io.BytesIO(b.getvalue())).convert('RGBA')); c[c[..., 3] == 0] = 0
    if not np.array_equal(a, c): return f, antes, antes, 'DIFERENTE'
    if b.tell() >= antes: return f, antes, antes, 'não ganha'
    with open(f + '.novo', 'wb') as s: s.write(b.getvalue())
    os.replace(f + '.novo', f); return f, antes, b.tell(), 'menor'

if __name__ == '__main__':
    A = sys.argv[1:] or [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'experimentos', 'mvp-deserto', 'arte')]
    l = [f for x in A for f in (glob.glob(os.path.join(x, '**', '*.png'), recursive=True) if os.path.isdir(x) else [x])]; conta = {}; a = d = 0
    with Pool(4) as P:
        for f, x, y, q in P.imap_unordered(um, l, 4):
            conta[q] = conta.get(q, 0) + 1; a += x; d += y
            if q == 'DIFERENTE': print('não troquei, ficaria diferente:', f)
    print(len(l), 'desenhos,', conta, f'{a / 1e6:.0f} MB -> {d / 1e6:.0f} MB')
