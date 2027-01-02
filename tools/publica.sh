#!/bin/sh
# Sobe o carimbo ?v=N, faz o commit com a mensagem dada e publica (no branch atual e no main, que é o site).
# Uso: sh tools/publica.sh "mensagem". Rode antes: bash tools/testa.sh (e tools/testa.sh geral), com FALHAS: 0.
set -e
cd "$(dirname "$0")/.."
N=$(grep -o "?v=[0-9]*" index.html | head -1 | cut -d= -f2)
M=$((N+1))
sed -i "s/?v=$N\b/?v=$M/g" jogo/*.js index.html
python3 tools/offline.py   # a lista de quem joga sem internet, sempre depois do carimbo
git add index.html sw.js offline.json jogo desenhos antigo fonts experimentos CLAUDE.md README.md docs tools
git commit -q -m "$1"
git push -q origin HEAD
git push -q origin HEAD:main
git log --oneline -1
echo "carimbo v=$M"
