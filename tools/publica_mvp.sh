#!/bin/sh
# Mini jogo: sobe o carimbo ?v=N, faz o commit com a mensagem dada e publica (no branch atual e no main, que é o site).
# Uso: sh tools/publica_mvp.sh "mensagem". Rode antes: python3 experimentos/mvp-deserto/teste_mvp.py (precisa dar FALHAS: 0).
set -e
cd "$(dirname "$0")/../experimentos/mvp-deserto"
N=$(grep -o "?v=[0-9]*" index.html | head -1 | cut -d= -f2)
M=$((N+1))
sed -i "s/?v=$N/?v=$M/g" *.js index.html
cd ../..
python3 tools/offline.py   # a lista de quem joga sem internet, sempre depois do carimbo
git add experimentos CLAUDE.md docs tools
git commit -q -m "$1"
git push -q origin HEAD
git push -q origin HEAD:main
git log --oneline -1
echo "carimbo v=$M"
