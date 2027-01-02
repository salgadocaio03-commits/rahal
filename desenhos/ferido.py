"""Rahal: o corpo ferido. Uma pose de parado e um passo de oito quadros para cada lugar machucado, e um jeito para cada raça.

    python3 ferido.py andarilho [--camadas=base,calca]   # o protagonista: arte/heroi/andarilho_<camada>_<grupo>.png
    python3 ferido.py bandido1                           # quem luta: arte/gente/bandido1_<grupo>.png e bandido1_ferido.json
    python3 ferido.py hiena                              # bicho: arte/bichos/hiena_<grupo>.png e hiena_ferido.json
    ... --previa=/tmp/x --so=baixo --colunas=mancae3     # só para olhar: um desenho solto

Os grupos de quem anda em pé: manca (mancae = perna esquerda, mancad = direita), braco (bracoe, bracod), costela e tonto (cabeça).
Os dos bichos: pata, corpo e tonto. O quadro 0 é parado; 1 a 8 são o passo.
Humano: apoia a mão na coxa, segura o braço, abraça as costelas, leva a mão à testa.
Escamado: pula encolhido numa perna só com a cauda de contrapeso, recolhe a garra no peito, quase arrasta a barriga, balança a cabeça baixa.
Casco: a perna trava e gira para o lado, o braço cai solto do ombro, o tronco emperra torto, a cabeça tomba e dá trancos.
A mão da arma fica sempre no ângulo do boneco parado: a arma do jogo serve nela sem desenho novo."""
import json
import math
import os
import runpy
import sys
import tempfile

import bpy
import numpy as np
from mathutils import Matrix, Vector
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from gente import F, LADOS, r  # noqa: E402
import gente as N  # noqa: E402

TIPOS = ['mancae', 'mancad', 'bracoe', 'bracod', 'costela', 'tonto']
GRUPO = {'mancae': 'manca', 'mancad': 'manca', 'bracoe': 'braco', 'bracod': 'braco', 'costela': 'costela', 'tonto': 'tonto', 'pata': 'pata', 'corpo': 'corpo'}
QUADROS = ['%s%d' % (t, i) for t in TIPOS for i in range(9)]
FERAS = ['pata', 'corpo', 'tonto']
MODULO = {**{n: 'gente5' for n in ('ravi brita pequi guarda_ferrugem guarda_pf escolta corrente_a corrente_b raspador bandido1 bandido2 bandido3 dente brasa capataz cao_velho mao_torta viuva '
                                   'ilario ze_faisca ticao riscado fagulha borralho cinza carvao rato selvagem').split()},
          'cobra_estrada': 'gente7', 'cascalho': 'gente7', 'cravo': 'gente8', 'soldado': 'gente8', 'dourado': 'gente9', 'aurea': 'gente9',
          'serra': 'gente10', 'serrador_a': 'gente10', 'serrador_b': 'gente10', 'cida': 'gente13', 'no_cego': 'gente13',
          'jurema': 'gente14', 'sangrador': 'gente14', 'folheiro': 'gente14', 'grauna': 'gente15', 'rebite': 'gente15', 'nina': 'gente15', 'craca': 'gente15', 'fiscal': 'gente15',
          'sume': 'gente16', 'falso': 'gente16', 'pedra': 'gente16', 'corisca': 'gente16',
          'setecortes': 'gente17', 'calado': 'gente17', 'bigorna': 'gente17', 'ilda': 'gente17', 'tamanco': 'gente17', 'faisca': 'gente17', 'escoltasua': 'gente17'}
RACA_DE = {'pequi': 'escamado', 'selvagem': 'casco', 'escamado': 'escamado', 'sarko': 'escamado', 'casco': 'casco'}
RACA = ['humano']
FUNDO = [0]                # quem tem barriga grande: a mão pousa mais para a frente
BARRIGA = {'ilario': 9, 'brasa': 5, 'capataz': 6, 'cascalho': 6, 'cravo': 3, 'dente': 3, 'serrador_a': 3, 'craca': 5, 'pedra': 3}


def leva(J, lado, alvo, dica):
    """Braço de dois ossos: a mão chega em alvo e o cotovelo cai o mais perto possível de dica (os dois na conta do tronco)."""
    om = J['ombro_' + lado].location.copy()
    a, b = J['cotovelo_' + lado].location.length, J['punho_' + lado].location.length + 6.5
    v = alvo - om
    d = max(abs(a - b) + 0.5, min(a + b - 0.3, v.length))
    e = v.normalized()
    k = (a * a + d * d - b * b) / (2 * d)
    alt = math.sqrt(max(0.0, a * a - k * k))
    p = (dica - om) - e * (dica - om).dot(e)
    co = om + e * k + p.normalized() * alt                # o cotovelo
    u, w = (co - om).normalized(), (om + e * d - co).normalized()
    f = (w - u * w.dot(u)).normalized()                   # para onde o antebraço dobra
    z, y = -u, -f
    m = Matrix((y.cross(z), y, z)).transposed()
    J['ombro_' + lado].rotation_euler = m.to_euler('XYZ')
    J['cotovelo_' + lado].rotation_euler = (-math.acos(max(-1.0, min(1.0, u.dot(w)))), 0, 0)
    J['punho_' + lado].rotation_euler = (0, 0, 0)


def parte(q):
    return q[:-1], int(q[-1])


# ---------- quem anda em pé ----------
def pose(J, q):
    raca, (tipo, n) = RACA[0], parte(q)
    ruim = {'e': 'esq', 'd': 'dir'}.get(tipo[-1]) if tipo[:-1] in ('manca', 'braco') else None
    base = tipo[:-1] if ruim else tipo
    f0 = 2 * math.pi * (n - 1) / 8 if n else None
    sn, cs = (math.sin(f0), math.cos(f0)) if n else (0.0, 0.0)
    fase = {'esq': f0, 'dir': None if f0 is None else f0 + math.pi}
    tranco = (-1) ** n if n else 0

    def gira(no, x=0.0, y=0.0, z=0.0):
        J[no].rotation_euler = (r(x), r(y), r(z))

    def S(lado):
        return -1 if lado == 'esq' else 1

    def perna(lado, coxa, joelho, abre=4, pe=0.0, apoia=True):
        s = S(lado)
        gira('coxa_' + lado, coxa, abre * -s)
        gira('joelho_' + lado, joelho)
        gira('tornozelo_' + lado, -(coxa + joelho) + pe, -abre * -s)
        if apoia:
            alt.append((F.COXA * math.cos(r(coxa)) + F.CANELA * math.cos(r(coxa + joelho))) * math.cos(r(abre)))
    alt = []
    for lado, s in LADOS:      # o ombro caído do Casco volta para o lugar nas outras poses
        k = 'z0_' + lado
        o = J['ombro_' + lado]
        if k not in o:
            o[k] = o.location.z
        o.location.z = o[k]
    J['pelve'].location.x = 0
    gira('pelve')
    T = [6, 0, 0]              # tronco: inclina, tomba, gira
    C = [-3, 0, 0]
    sobe = 0.0

    def passo(amp, joelho, dobra, abre=4, senta=0.0):
        for lado, _ in LADOS:
            f = fase[lado]
            a, b = (math.sin(f), max(0.0, math.cos(f))) if n else (0.0, 0.0)
            perna(lado, -amp * a - senta * 0.5 - (0 if n else 2), joelho + senta + dobra * b ** 1.3, abre)

    if base == 'manca':
        bom, s = ('dir' if ruim == 'esq' else 'esq'), S(ruim)
        sb, cb = (math.sin(fase[ruim]), math.cos(fase[ruim])) if n else (0.0, 0.0)
        cai, vai = max(0.0, -cb), max(0.0, cb)            # em cima da perna ruim; a perna ruim no ar
        if raca == 'humano':
            if n:
                perna(ruim, -13 * sb - 4, 6 + 10 * vai, 5, 10 * vai)
                perna(bom, 24 * sb, 10 + 36 * cai ** 1.3, 3)
                T, C = [11 + 10 * cai, s * (8 * cai - 3 * vai), s * 5 * sb], [-2 + 4 * cai, -s * 4 * cai, 0]
            else:
                perna(bom, -1, 3, 4)
                perna(ruim, -17, 27, 6, 6, False)
                T, C = [12, -s * 5, s * 3], [2, s * 3, s * 6]
        elif raca == 'escamado':                          # a ruim encolhida no ar: pula na boa
            if n:
                perna(bom, 22 * sb - 20, 40 + 20 * cai, 5)
                perna(ruim, -38 + 7 * sb, 80, 8, 24, False)
                sobe = 9 * cai
                T, C = [25 + 7 * vai, -s * 8, s * 6 * sb], [-20 - 4 * vai, s * 5, 0]
            else:
                perna(bom, -20, 38, 5)
                perna(ruim, -34, 76, 9, 22, False)
                T, C = [24, -s * 9, 0], [-20, s * 6, 0]
        else:                                             # travada: vai reta, dando a volta por fora
            if n:
                perna(bom, 19 * sb, 9 + 32 * cai, 4)
                perna(ruim, -15 * sb, 0, 4 + 20 * vai, 0, cb <= 0.1)
                sobe = 2.5 * vai
                T, C = [5 + 2.5 * tranco, -s * 13 * vai + s * 5 * cai, -s * 9 * vai], [-3 - 2 * tranco, s * 7 * vai, 0]
            else:
                perna(bom, -2, 5, 4)
                perna(ruim, 3, 0, 15, 0, False)
                T, C = [5, -s * 9, -s * 5], [-3, s * 6, 0]
    elif base == 'braco':
        s = S(ruim)
        if raca == 'humano':
            passo(20, 8, 30)
            T, C = [11, s * 6, s * 4 + 3 * sn], [-1, s * 5, s * 8]
        elif raca == 'escamado':
            passo(19, 8, 26, 5, 26)
            T, C = [23, s * 5, s * 9 + 3 * sn], [-19, 0, -s * 7]
        else:
            passo(20, 5, 26)
            T, C = [4 + 1.5 * tranco, s * 10, 4 * sn], [-2, -s * 8, 0]
            J['ombro_' + ruim].location.z -= 5
    elif base == 'costela':
        if raca == 'humano':
            passo(14, 12, 20, 4, 6)
            T, C = [25 + 2 * abs(sn), -8, 4 + 2 * sn], [-7, 3, 0]
        elif raca == 'escamado':
            passo(14, 10, 14, 7, 42)
            T, C = [40 + 3 * sn, -5, 4 * sn], [-27, 4, 6 * sn]
        else:                                             # a coluna emperrou torta: anda de lado, aos trancos
            passo(16, 6, 20)
            T, C = [9 + 4 * tranco, 16, 17], [-4 - 3 * tranco, -13, -9]
    else:                                                 # a cabeça: anda em zigue-zague
        J['pelve'].location.x = 5 * sn if n else 0
        if raca == 'humano':
            passo(16, 10, 24, 1 if n else 6, 4)
            T, C = [11 + 3 * cs, 7 * sn - 3, 5 * sn], [15, -10, -6]
        elif raca == 'escamado':
            passo(16, 8, 20, 6, 30)
            T, C = [27, 5 * sn, 6 * sn], [6, 9, -24 * sn if n else 14]
        else:
            passo(18, 5, 26, 3)
            T, C = [4, 4 * sn, 3 * sn], [14, 34, 10 * tranco]
    J['pelve'].location.z = F.TORNOZELO + max(alt) + sobe
    gira('tronco', *T)
    gira('cabeca', *C)

    # a mão da arma: sempre no mesmo ângulo do boneco parado
    solto = 0
    if base == 'braco' and ruim == 'dir':
        solto = (7 if raca == 'casco' else 3) * math.sin(f0 - 1.1) if n else 0
    elif n:
        solto = 4 * sn
    cot = -4 if base == 'braco' and ruim == 'dir' else -10
    J['ombro_dir'].rotation_euler = (r(-7 - T[0] - cot + solto), r(-7 - T[1]), r(-T[2]))
    gira('cotovelo_dir', cot)
    gira('punho_dir')

    # a outra mão é a que segura a dor
    balanca = 20 * sn if n else 0                         # vai ao contrário da perna do mesmo lado

    def esq(ox, oy, c, oz=0, pun=0):
        J['ombro_esq'].rotation_euler = (r(ox), r(oy), r(-oz))
        gira('cotovelo_esq', c)
        gira('punho_esq', pun)

    def pega(ponto, dica):
        leva(J, 'esq', ponto, Vector(dica))
    B = FUNDO[0]
    if base == 'manca':
        if raca == 'humano' and ruim == 'esq':
            pega(J['tronco'].matrix_basis.inverted() @ J['coxa_esq'].matrix_basis @ Vector((-1, -8.5, -17)), (-34, 6, 14))
        elif raca == 'humano':
            esq(-12 + balanca * 0.6 - T[0] * 0.5, 30, -42)
        elif raca == 'escamado':
            esq(-46 + 8 * cs, 24, -46, 0, 20)
        else:
            esq(-T[0] + 6 * tranco, 15, -10)
    elif base == 'braco':
        if ruim == 'esq' and raca == 'humano':
            esq(-16 + 2 * cs, 2, -98, -42)
        elif ruim == 'esq' and raca == 'escamado':
            esq(-50, 8, -138, -14, 30)
        elif ruim == 'esq':                               # pendurado: balança atrasado e dobra para o lado errado
            esq(-T[0] + (30 * math.sin(f0 - 1.3) if n else 0), 5 - T[1], 9 + (9 * math.sin(f0 - 2) if n else 0), 0, -14)
        elif raca == 'casco':
            esq(balanca - T[0], 8, -20)
        else:
            alto = -4 if raca == 'escamado' else -15
            pega(J['ombro_dir'].matrix_basis @ Vector((-1.5, -7.5, alto)), (-14, -30 - B, 24))
    elif base == 'costela':
        if raca == 'humano':
            pega(Vector((-5, -13 - B, 23)), (-32, -10, 20))
        elif raca == 'escamado':
            pega(Vector((1, -13.5 - B, 15)), (-28, -14, 16))
        else:
            esq(-T[0] - 18 + 4 * tranco, 16, -34)
    elif raca == 'humano':
        pega(J['cabeca'].matrix_basis @ Vector((-11, -13.5, 6)), (-32, -26, 40))
    elif raca == 'escamado':
        esq(-40 + balanca * 0.4, 30, -40, 0, 14)
    else:
        esq(balanca * 1.1 - T[0], 8, -14)


def cauda(J, q):
    """A cauda do Escamado: contrapeso alto no pulo, arrastando quando a dor é na barriga."""
    if 'cauda' not in J:
        return
    tipo, n = parte(q)
    f = 2 * math.pi * (n - 1) / 8 if n else 0
    x, z = {'mancae': (-120, 10), 'mancad': (-120, -10), 'costela': (-152, 0), 'tonto': (-136, 0)}.get(tipo, (-138, 0))
    amp = {'costela': 4, 'tonto': 24, 'mancae': 8, 'mancad': 8}.get(tipo, 12)
    J['cauda'].rotation_euler = (r(x + (9 * math.cos(f) if n and tipo.startswith('manca') else 0)), 0, r(z + amp * math.sin(f) * (1 if n else 0)))


def passos(J, tipos):
    """Quanto o pé apoiado anda para trás em cada quadro (o jogo avança a animação por essa conta) e qual pé está no chão."""
    out = {}
    pes = {}
    for t in tipos:
        for i in range(1, 9):
            bpy.context.scene.frame_set(F.QUADROS.index('%s%d' % (t, i)) + 1)
            bpy.context.view_layer.update()
            pes[t, i] = {k: J['tornozelo_' + l].matrix_world.translation.copy() for k, l in (('pe', 'esq'), ('pd', 'dir'))}
        chao = min(p.z for (tt, _), d in pes.items() if tt == t for p in d.values())
        d, ap = [], []
        for i in range(1, 9):
            j = i % 8 + 1
            v = {k: pes[t, j][k].y - pes[t, i][k].y for k in ('pe', 'pd') if min(pes[t, i][k].z, pes[t, j][k].z) < chao + 4}
            k = max(v, key=v.get) if v else None
            d.append(v[k] if v and v[k] > 1.5 else None)
            ap.append(k or 'ar')
        med = sum(x for x in d if x) / max(1, sum(1 for x in d if x))
        out[t] = {'d': [round(x if x else med * 0.8, 1) for x in d], 'apoio': ap}
    return out


# ---------- guardar: uma folha por grupo, com paleta (metade do peso, as mesmas cores) ----------
def salva(pecas, saida, cols):
    qs = sorted(pecas.items(), key=lambda t: -t[1][2].shape[0])
    area = sum(im.shape[0] * im.shape[1] for _, (_, _, im) in qs)
    larg = 1024 if area < 700000 else 2048
    x, y, alto, pos = 0, 0, 0, {}
    for k, (fx, fy, im) in qs:
        h, w = im.shape[:2]
        if x + w > larg:
            x, y, alto = 0, y + alto + 1, 0
        pos[k] = [x, y, w, h, fx, fy]
        x, alto = x + w + 1, max(alto, h)
    a = np.zeros((max(1, y + alto), larg, 4), np.uint8)
    for k, (ax, ay, w, h, _, _) in pos.items():
        a[ay:ay + h, ax:ax + w] = pecas[k][2]
    a[a[..., 3] == 0] = 0
    v = a.copy().view(np.uint32)[..., 0]
    u, i = np.unique(v, return_inverse=True)
    if len(u) <= 256:
        cs = u.view(np.uint8).reshape(-1, 4)
        im = Image.fromarray(i.reshape(v.shape).astype(np.uint8), 'P')
        im.putpalette(cs[:, :3].tobytes())
        im.save(saida + '.png', optimize=True, transparency=bytes(cs[:, 3]))
    else:
        Image.fromarray(a).save(saida + '.png', optimize=True)
    print('salvo:', os.path.basename(saida), a.shape, len(u), 'cores', flush=True)
    return pos


def abre(caminho):
    info = json.load(open(caminho + '.json'))
    im = np.array(Image.open(caminho + '.png').convert('RGBA'))
    return info, {k: (dx, dy, im[y:y + h, x:x + w]) for k, (x, y, w, h, dx, dy) in info['quadros'].items()}


def reparte(tmp, saida, extra):
    """Do desenho inteiro para uma folha por grupo e um .json só."""
    info, pecas = abre(tmp)
    cols = info['colunas']
    gs = [GRUPO[c[:-1]] for c in cols]
    quadros = {}
    for g in dict.fromkeys(gs):
        quadros.update(salva({k: p for k, p in pecas.items() if gs[int(k.split(',')[1])] == g}, saida + '_' + g, cols))
    out = {'quadros': quadros, 'colunas': cols, 'grupos': gs, 'linhas': info['linhas'], 'pes': info['pes'], 'dens': info['dens'], **extra}
    if 'ancoras' in info:
        out['ancoras'] = info['ancoras']
    with open(saida + '_ferido.json', 'w') as f:
        json.dump(out, f, separators=(',', ':'))


def op(n, d=None):
    return next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)


def de_gente(nome):
    RACA[0], FUNDO[0] = RACA_DE.get(nome, 'humano'), BARRIGA.get(nome, 0)
    pose0, animar0, guarda = F.pose, F.animar, {}
    F.QUADROS = QUADROS

    def animar(J):
        if 'armas' in J:           # o boneco de referência: a mão dele parado, que é onde a arma do jogo está
            F.pose = lambda J, q: pose0(J, 'parado')
            animar0(J)
            F.pose = pose
            return
        do_jeito = F.pose          # a pose com o jeito da pessoa (saia, capa, avental)

        def tudo(J, q):
            do_jeito(J, q)
            cauda(J, q)
        F.pose = tudo
        animar0(J)
        F.pose = do_jeito
        guarda['passos'] = passos(J, TIPOS)
    F.pose, F.animar = pose, animar
    fora = op('previa')
    tmp = fora or os.path.join(tempfile.mkdtemp(prefix='rahal_ferido_'), 'x')
    sys.argv = [nome + '.py', nome, '--previa=' + tmp, '--amostras=' + op('amostras', '11'), '--colunas=' + (op('colunas') or ','.join(QUADROS))] + ([a for a in sys.argv if a.startswith('--so=')])
    import gente
    if nome == 'joca':
        gente.main()
    else:
        runpy.run_path(os.path.join(AQUI, MODULO[nome] + '.py'), run_name='__main__')
    if not fora:
        reparte(tmp, os.path.join(N.SAIDA, nome), {'passos': guarda['passos']})


def main():
    nome = sys.argv[1]
    if nome in ('andarilho', 'escamado', 'casco', 'sarko') or nome == 'joca' and '--gente' not in sys.argv:
        import heroi
        sys.argv.append('--ferido')
        heroi.main()
    elif nome in MODULO or nome == 'joca':
        de_gente(nome)
    else:
        import ferido_bichos
        ferido_bichos.main(nome)


if __name__ == '__main__':
    sys.modules['ferido'] = sys.modules['__main__']      # heroi.py e ferido_bichos.py usam este mesmo módulo
    main()
