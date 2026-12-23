# Efeitos sonoros: Mina Funda, Farol, itens novos e Torre

**Estado (23/12/2026):** os sons estão prontos em `experimentos/mvp-deserto/efeitos.js`. **Nada está ligado no jogo nem publicado.** Falta o Caio ouvir.
Tudo é feito na hora, sem arquivo de áudio no jogo. Pedido dele: não ligar até ele avisar.

**Para ouvir:** `amostras/efeitos/ouvir.html` (um quadro por som, com código) ou os seis `.mp3` ao lado, na mesma ordem. Estão 9 dB mais altos que no jogo.

## Como o arquivo funciona
- `efeitos.nome(...)`: toca uma vez. Sai do lado da tela que o `som.js` estiver usando.
- `continuo.nome(força, lado)`: som que dura (`ventoTorre`, `vagonete`, `roda`, `cabo`, `haste`). Chamar a cada quadro, com a força de 0 a 1. **Chamar também com 0** por mais de 3 segundos ao parar: é assim que ele some e se desmonta. Existe um de cada por vez.
- `som.js` ganhou uma linha só, `pecas()`, que empresta as peças básicas. Volume, eco e abafado do jogo valem para os efeitos novos.

## O que falta ligar, quando o Caio avisar
**Primeiro, no `jogo.js`** (os números de linha mudam; procurar pelo nome):
1. `import { ligaEfeitos, efeitos, continuo, aquece } from './efeitos.js?v=VERSÃO'` e `pecas` na importação do `som.js`. Conferir que o carimbo de versão alcança o arquivo novo.
2. Logo depois de cada `ligaSom()`, se `pecas()` devolver algo: `ligaEfeitos(pecas())`. Antes disso os efeitos dão erro.
3. O `som.em(x)` só conhece os sons antigos. Para um efeito vir do lado certo: `lado(pan); efeitos.nome(); lado(0)`, com a mesma conta de `pan` do `som.em`.
4. `aquece()` uma vez, ao entrar na mina, na Torre ou ao pegar a pá (a conta leva uns 80 ms aqui): melhor durante a tela escura da porta.

### Mina Funda e Farol
| Quando | Chamar |
|---|---|
| Passo na tábua velha / na escada / no sal de dentro | `passoMadeiraVelha(correndo, perto)`, `degrau(perto)`, `passoSalDuro(correndo, perto)`. Três tipos de chão novos em `chaoEm` (`imersao.js`) e no lugar do `som.passo` |
| Gota | `gota(volume, fundo)` a cada 3 a 12 s; `fundo` 0,2, 0,6 e 1 nos três andares |
| Cavar demais no mesmo lugar | `pedraSolta()` como primeiro aviso, `escoraEstala()` como último, e uns 2 s depois `desabamento()` (dura uns 7 s; tremor da tela no começo) |
| Vagonete | `continuo.vagonete(velocidade, lado)`; `vagoneteFreia()` ao segurar; `vagoneteBate()` no fim da linha |
| Lamparina | `lamparinaAcende()` (a luz sobe em 0,45 s), `lamparinaFalha()` sem óleo, `lamparinaApaga()` |
| Luz do Farol | `farolAcende()` (a luz sobe em 1,2 s) |
| Casco rangendo | `cascoRange(volume)` a cada 15 a 40 s dentro do Farol, de lados diferentes; mais vezes com vento |
| Nada-sal por baixo | `nadaSal(volume, de, para)`, com os lados de onde ele vem e para onde vai |

### Itens novos
`peso` é o `pesoDe(arma)`. `chapa` é verdadeiro se o alvo usa armadura.

| Item | Golpe ou uso | Acerto e resto |
|---|---|---|
| Escudo | `escudoSobe()`, `escudoCostas()` | `escudoBloqueia(peso, 'corte'/'pancada'/'flecha')` no lugar de `som.bloqueio`; `escudoAbre()` no lugar de `som.quebra` |
| Corrente | `correnteGolpe(peso)` | `correnteAcerta(peso, chapa)`; `correnteEnrosca()` se o alvo bloqueava; `correnteDesarma()` no golpe forte; `correnteMexe()` em um passo a cada dois |
| Soqueira | `som.vento_golpe` de hoje | `soqueiraAcerta(chapa)` |
| Furador | `furadorAr()` | `furadorAcerta(chapa)` |
| Facas gêmeas | `facasGolpe()` | `facasAcertam(chapa)`: já toca os dois cortes, com 0,13 s entre eles |
| Funda | `fundaGira(segundos)`, `fundaSolta()` | `pedraBate('areia'/'pedra'/'madeira'/'metal'/'corpo')` onde ela cair |
| Arpão | `arpaoLanca()` | `arpaoPrende()`, `continuo.cabo(força)` puxando, `caboSolta()` |
| Zarabatana | `zarabatana()` | `dardoAcerta()` |
| Boleadeiras | `boleadeiraGira(segundos)`, `boleadeiraVoa()` | `boleadeiraEnrola()`: o corpo cai em 0,62 s |
| Haste dos raios | `hasteGolpe()`, `hasteFinca('areia'/'pedra')` | `continuo.haste(força)` quando o raio está para cair |
| Vestir | `veste('pano'/'feltro'/'muda'/'mascara'/'lastro'/'armacao'/'odre')`. Poncho, roupa de criado e pano azul usam `pano` | |
| Máscara no rosto | | `respiraMascara()` a cada 4 s correndo ou no ar pesado; calada no resto |
| Calçados | | `passoFeltro`, `passoDuna(correndo, chão)`, `passoLastro` no lugar do `som.passo` |
| Armação, odre | | `armacaoRange()` um passo a cada 3 ou 4; `odreBalanca()` um a cada 2, só com água |
| Pá | `paCava('areia'/'terra'/'sal'/'pedra')` a cada pazada (1,25 s) | `paAchou()`, `paAlisa()` ao tapar |
| Luneta, gazuas | `lunetaAbre()`, `lunetaFecha()`; `gazuaMexe()` a cada segundo | `gazuaAbre()`, `gazuaQuebra()` |
| Corda com gancho | `ganchoGira(segundos)` | `ganchoPrende()`, `ganchoEscapa()`, `cordaSobe()` a cada 0,65 s |
| Algemas | `algemaFecha()`, `algemaAbre()` | `algemaAnda()` nos passos do preso |
| Agulha e linha, chá | `costura()` por ponto, `cha()` | |
| Muda, tinta azul, garrafa do olho | `folhagem()`, `vidroTilinta()`, `garrafaOlho()` | `tintaQuebra()` |

### Torre
| Quando | Chamar |
|---|---|
| Vento | `continuo.ventoTorre(força)`: 1 no forte, 0,2 na folga, 0 no olho. A troca entre forte e folga é do jogo, em uns 4 s; as lufadas curtas já estão no som. **Baixar o vento comum do `ambiente` lá**, senão os dois se somam |
| Raio | `const s = estaloRaio(1.5)` avisa, e o raio cai `s` segundos depois: `raio(longe)` junto com o clarão. `longe` de 0 a 1; o trovão já sai atrasado |
| Rodas | `rodaPresa()` emperrada; `rodaSolta()`, `continuo.roda(velocidade)` girando, `rodaTrava()` no fim |
| Bombas | `bombaTorre(volume)` a cada 2,4 s. Bomba cansada: mais espaço entre as batidas. Parou: não chamar |

## O que escolhi sozinho
- **Lamparina, Farol e Nada-sal ganharam sons que não estavam na lista** (falhar, apagar, a luz grande, o bicho por baixo), porque o plano da mina diz que no escuro o som conta.
- **Todos os 30 itens têm som**, também os que não são arma nem ferramenta. A soqueira no ar usa o som de hoje.
- **Feltro, zarabatana e costura são quase mudos** de propósito: é a graça desses itens.
- **A garrafa do olho** deixa uma nota limpa no ar por uns 4 segundos. Não explica nada; se parecer explicar demais, é só tirar.
- **Os sons não chamam guarda nem bicho.** Barulho que alguém ouve é regra do jogo (`barulho()`), e fica para quem ligar os itens.

## Medido
- `grava_efeitos.py`: as 63 amostras gravadas com o `som.js` de verdade. Nenhuma estoura. Golpes e bloqueios novos ficam perto dos de hoje; o raio em cima fica na altura do golpe crítico.
- `teste_efeitos.py`, com o jogo aberto: 99 toques e os 5 sons que duram, sem erro. O mais pesado ocupou o jogo por uns 3 ms, e nenhum som ficou ligado no fim.
- Exagero de propósito (três sons juntos, vinte vezes por segundo): não estoura; a conta do som sobe de uns 3,5% para 16% de um núcleo.
- `teste_imersao.py`: passou.
- **Não medido:** se parecem o que deviam (só o ouvido do Caio diz), como ficam misturados à música numa briga, o PC dele e os itens de verdade, que ainda não existem no jogo.
