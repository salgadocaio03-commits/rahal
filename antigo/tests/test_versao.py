"""Confere o carimbo de versão: todo import, o worker, as fontes e o título usam a versão de js/core.js."""
import re, sys, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent
v = re.search(r"VERSION = '([^']*)'", (raiz / 'js' / 'core.js').read_text()).group(1)
ruins = []
pad = re.compile(r"""(?:from\s+|import\s*\(\s*|new URL\(\s*)['"](\.{1,2}/[^'"]+)['"]""")
for f in sorted((raiz / 'js').glob('*.js')):
    for m in pad.finditer(f.read_text()):
        if not m.group(1).endswith('?v=' + v): ruins.append(f'{f.name}: {m.group(1)}')
h = (raiz / 'index.html').read_text()
for m in re.finditer(r"""(?:src|url)\(?['"]?([^'")\s]+\.(?:js|woff2)[^'")\s]*)""", h):
    if not m.group(1).endswith('?v=' + v): ruins.append('index.html: ' + m.group(1))
if f'<title>Rahal · v{v}</title>' not in h: ruins.append('index.html: título sem a versão ' + v)
print('versão', v, '| sem carimbo certo:', ruins or 'nenhum')
sys.exit(1 if ruins else 0)
