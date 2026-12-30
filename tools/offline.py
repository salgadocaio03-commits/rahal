"""Lista de tudo o que o mini jogo precisa para abrir sem internet: experimentos/mvp-deserto/offline.json.
    python3 tools/offline.py          escreve a lista (rode depois de subir o carimbo, como último passo antes de publicar)
    python3 tools/offline.py confere  diz se a lista está em dia (sai com 1 se não estiver)
Cada linha: caminho a partir da pasta do jogo -> [marca do conteúdo, tamanho]. Só o que está no git entra (fotos, testes e papéis ficam de fora)."""
import hashlib, json, os, re, subprocess, sys
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); JOGO = 'experimentos/mvp-deserto'
def monta():
    os.chdir(RAIZ); f = {}
    for a in subprocess.check_output(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard', JOGO + '/*.js', JOGO + '/index.html', JOGO + '/arte', 'experimentos/sprite-detalhado', 'fonts']).decode().split('\0'):
        if not a or not re.search(r'\.(js|html|json|png|jpg|webp|woff2|ttf|otf|mp3|ogg|wav)$', a) or a.endswith('/sw.js') or not os.path.exists(a): continue
        with open(a, 'rb') as s: b = s.read()
        f[os.path.relpath(a, JOGO)] = [hashlib.sha256(b).hexdigest()[:20], len(b)]
    v = int(re.search(r'\?v=(\d+)', open(JOGO + '/index.html').read()).group(1))
    return {'v': v, 'mega': round(sum(x[1] for x in f.values()) / 1e6), 'f': dict(sorted(f.items()))}
if __name__ == '__main__':
    novo = monta(); d = JOGO + '/offline.json'; t = json.dumps(novo, separators=(',', ':'))
    if 'confere' in sys.argv:
        igual = os.path.exists(d) and open(d).read() == t; print('offline.json', 'em dia' if igual else 'ATRASADO: rode python3 tools/offline.py'); sys.exit(0 if igual else 1)
    open(d, 'w').write(t); print(len(novo['f']), 'arquivos,', novo['mega'], 'MB, carimbo', novo['v'])
