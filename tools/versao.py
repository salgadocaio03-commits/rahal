#!/usr/bin/env python3
"""Carimba ?v=VERSAO em todos os imports, no worker, nas fontes e no título.
Uso: python3 tools/versao.py          (lê a versão de js/core.js)
     python3 tools/versao.py 0.1.1    (troca a versão em js/core.js e carimba)
"""
import re, sys, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent
core = raiz / 'js' / 'core.js'
src = core.read_text()
if len(sys.argv) > 1:
    src = re.sub(r"VERSION = '[^']*'", f"VERSION = '{sys.argv[1]}'", src)
    core.write_text(src)
v = re.search(r"VERSION = '([^']*)'", src).group(1)
pad = re.compile(r"""((?:from\s+|import\s*\(\s*|new URL\(\s*)['"])(\.{1,2}/[^'"?]+?\.m?js)(?:\?v=[^'"]*)?(['"])""")
for f in sorted((raiz / 'js').glob('*.js')):
    t = f.read_text(); n = pad.sub(lambda m: f"{m.group(1)}{m.group(2)}?v={v}{m.group(3)}", t)
    if n != t: f.write_text(n)
idx = raiz / 'index.html'
h = idx.read_text()
h = re.sub(r"(\.(?:js|woff2))\?v=[^'\"]*", rf"\1?v={v}", h)
h = re.sub(r"<title>Rahal · v[^<]*</title>", f"<title>Rahal · v{v}</title>", h)
idx.write_text(h)
print('versão', v)
