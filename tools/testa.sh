#!/bin/bash
# Testes do mini jogo. Sobe o próprio servidor e desliga no fim. Saídas em tests/out/ (fora do git).
#   bash tools/testa.sh                                   tudo, três por vez, menos o teste geral
#   bash tools/testa.sh geral                              o teste geral, sozinho (uns 10 minutos)
#   bash tools/testa.sh "gente teste_mapa.py 8000 gente"  só esses: "nome arquivo argumentos"
cd "$(dirname "$0")/.."; export S="$PWD/tests/out" URL=http://localhost:8000/; mkdir -p "$S"
python3 -m http.server 8000 >/dev/null 2>&1 & SRV=$!; trap 'kill $SRV' EXIT; sleep 0.7; cd jogo
um(){ set -- $1; n=$1; shift; timeout ${LIMITE:-600} python3 "$@" > "$S/$n.txt" 2>&1; r=$?; echo "== $n: $(grep -c '^OK' "$S/$n.txt") OK, saída $r"; grep -E "^FALHA |Error" "$S/$n.txt" | cut -c1-300; }; export -f um
if [ "$1" = geral ]; then LIMITE=1500; export LIMITE; um "geral teste_geral.py"; exit; fi
{ if [ $# -gt 0 ]; then printf '%s\n' "$@"; else
echo "dias teste_dias.py 8000"; echo "dia31 teste_dia.py 8000"; echo "sal teste_sal.py"; echo "estradas teste_estradas.py"; echo "analise teste_analise.py"
for x in aprende acampamento encaixe obra uso save casa oficina gente perigos; do echo "base_$x teste_base.py 8000 $x"; done
for x in nitido dinheiro bichos imersao cinzas arca conversas destino; do echo "$x teste_$x.py 8000"; done
for x in lugares mato folha serra cidade save encosta; do echo "verde_$x teste_verde.py 8000 $x"; done
for x in lugares vento povo bicho desenho encosta save peso; do echo "dunas_$x teste_dunas.py 8000 $x"; done
for x in ficha vestir golpe tiro controle roupa ferramenta carga lugar save peso desenho; do echo "itens_$x teste_itens.py 8000 $x"; done
for x in entrega "peso gesto" desenho caravanas conversa flechas corpos; do echo "carregar_${x%% *} teste_carregar.py 8000 $x"; done
for x in "peso juntos briga" passo portas tela menu corpo save muro; do echo "joca_${x%% *} teste_joca.py 8000 $x"; done
echo "placa teste_placa.py 8000"; echo "zoom teste_zoom.py 8000"; echo "som teste_som.py 8000"
for x in estoque troca camera; do echo "vitrine_$x teste_vitrine.py http://localhost:8000 $x"; done
for x in "preso soltar" juntos "menu save" "desenho loja quadro" "balcao cabe"; do echo "dois_${x%% *} teste_dois.py http://localhost:8000 $x"; done
for x in "save presos corpos armas" "desmaio falas oleo muro" "mapas fome luta prisao"; do echo "critica_${x%% *} teste_critica.py 8000 $x"; done
for x in "manha vigia" "brasa lenda" "patrulha sarko save" fuga larga; do echo "dureza_${x%% *} teste_dureza.py 8000 $x"; done
for x in regra roupas heroi gente bichos memoria; do echo "feridas_$x teste_feridas.py 8000 $x"; done
for x in humano escamado casco; do echo "cavar_$x teste_cavar.py 8000 $x"; done
for x in ritmo fontes luta vida deles aba controle save dano; do echo "hab_$x teste_habilidades.py 8000 $x"; done
for x in farol visita mina fundo queda save desenho; do echo "salnorte_$x teste_salnorte.py 8000 $x"; done
for x in 1 2 3; do echo "nitido_real_$x teste_nitido.py 8000 de_verdade $x/3"; done
for x in "textos estrada fogo" "humor embora rua" "perguntas save controle"; do echo "prosa_${x%% *} teste_prosa.py 8000 $x"; done
for x in "textos marcas radio" "mundo papeis consertos save"; do echo "segredo_${x%% *} teste_segredo.py 8000 $x"; done
for x in "nascer volta teto" rende "ajuda ferrugem velho save tela jogo"; do echo "rivais_${x%% *} teste_rivais.py 8000 $x"; done
for x in "queda menu corrente" "costas entrega gaiola" "morador venda dias" "conversa resgate" "bando chefe rival" "velho save controle desenho"; do echo "cativos_${x%% *} teste_cativos.py 8000 $x"; done
for x in lojas preparos servicos casas save desenho; do echo "biomas_$x teste_biomas.py 8000 $x"; done
for x in lugares gente ruinas; do echo "mundo_$x teste_mundo.py 8000 $x"; done
for x in "lugares sol areia" "agua papel" "barril tenda controle" "comida resgate" "notas save desenho"; do echo "vazio_${x%% *} teste_vazio.py 8000 $x"; done
for x in "planta verde" "save cartas" "tesouro papel"; do echo "mapanovo_${x%% *} teste_mapanovo.py 8000 $x"; done
for x in estradas gente canions bandos encarar esconde viagem abrigo riquezas feras save; do echo "mapa_$x teste_mapa.py 8000 $x"; done
for x in abrir portas; do echo "abrir_$x teste_abrir.py 8000 $x"; done
for x in 1 2 3; do echo "robo_$x teste_sem_travar.py 8000 semente=$x segundos=60 horas=9999"; done
for x in "guia controle itens motivos" "dicas falas mundo save desenho"; do echo "saber_${x%% *} teste_saber.py 8000 $x"; done
for x in "bolsos save peso" toque mapa "respeito desenho" escolta; do echo "miudezas_${x%% *} teste_miudezas.py 8000 $x"; done
for x in tela "mouse controle" "guarda comeca mundo" "barbeiro save antigo" desenho tudojunto peso; do echo "cara_${x%% *} teste_cara.py 8000 $x"; done
for x in "auto sair espaco" botoes fim; do echo "acabamento_${x%% *} teste_acabamento.py 8000 $x"; done
echo "brechas teste_brechas.py 8000"
echo "justo teste_justo.py 8000"
for x in arquivos rua luta heroi memoria; do echo "gente_$x teste_gente.py 8000 $x"; done; fi; } | xargs -d '\n' -P3 -I{} bash -c 'um "{}"'
# o jogo continua leve? No fim e com menos coisa junto, porque mede tempo
if [ $# = 0 ]; then printf '%s\n' "leve_1 teste_desempenho.py 8000 prova cidade,casas,luta,noite,base,dia" "leve_3 teste_desempenho.py 8000 prova grupo,chacina,feridos,costas,loja" "leve_4 teste_desempenho.py 8000 prova dormir,cheio,carregar,fuga" "leve_2 teste_desempenho.py 8000 prova parado,deserto,vazio,mapa,chuva,tempestade,paineis,salvar,tuneis,dunas,povo,farol,vista,mina" | xargs -d '\n' -P2 -I{} bash -c 'um "{}"'; fi
