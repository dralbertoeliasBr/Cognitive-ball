# Linha 4 — TEMPO e POSIÇÃO (processo, fatores, pesos)
Palmeiras x Sundowns, sáb 12/12/2026. Feito em 09/12/2026, antes do jogo.
Conta feita pelo script linha4_tempo_posicao.py (rodado; números abaixo saíram dele).

## Processo (6 passos, sempre iguais, para dar para repetir em série)
1. Gols esperados no jogo: Palmeiras 1,5 + Sundowns 1,1 = 2,6.
2. Base: como os gols se espalham no tempo no futebol em geral (blocos de 15').
3. Fatores do jogo multiplicam a base (abaixo).
4. Normaliza (soma volta a 100%) e calcula a chance de sair gol em cada bloco.
5. Tempo do jogo: 1º tempo, 2º tempo, prorrogação, pênaltis.
6. Posição de quem marca.

## Fatores e pesos (multiplicadores)
- Início de semifinal, cautela: 0-15' x0,90
- Cansaço (3 dias de descanso, 2º jogo em Doha): 61-75' x1,05 e 76-90+' x1,10
- Demais blocos x1,00
(Base geral: 13 / 15 / 18 / 16 / 17 / 21 % — números típicos do futebol, de memória, A VERIFICAR.)

## Resultado: minutos
| Bloco | % dos gols | Chance de sair gol no bloco |
|---|---|---|
| 0-15 | 11,5 | 26% |
| 16-30 | 14,8 | 32% |
| 31-45+ | 17,7 | 37% |
| 46-60 | 15,7 | 34% |
| 61-75 | 17,6 | 37% |
| 76-90+ | 22,7 | 45% |
Bloco mais provável: 76-90+ (cansaço + quem perde se lança).

## Resultado: tempo
- 1º tempo 44% dos gols · 2º tempo 56%
- 1º gol antes dos 35': 57%
- 0x0 no tempo normal: 7%
- Prorrogação: 27% (= empate no P1) · Pênaltis: ~14% (metade das prorrogações)

## Resultado: posição de quem marca (Palmeiras)
- Centroavante 36% · Ponta/meia ofensivo 30% · Zagueiro/lateral em bola parada 16%
- Volante/meia central 14% · Gol contra 4%
(Escanteio/bola parada = cerca de 1 gol em 4; combina com o "4º gol de escanteio" do Sounavy.)

## Nota depois do jogo
- Minutos: nota de Brier por bloco (teve gol? 1 ou 0), soma dos 6. Menor = melhor.
- Tempo: acertou em qual tempo saiu mais gol? 1 ponto. Prorrogação/pênaltis: Brier.
- Posição: para cada gol, a chance dada à posição de quem marcou (pela regra da função).

## Antítese
A base é média geral, não Palmeiras nem Sundowns; os multiplicadores são escolha do Claude.
Melhora com dado real dos dois times (minutos dos gols na temporada). Só vale em série.
