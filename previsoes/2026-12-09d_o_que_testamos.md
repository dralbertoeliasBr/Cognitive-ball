# O que estamos testando — 5 previsões, 3 linhas
Palmeiras x Sundowns, sáb 12/12/2026, 14h, Doha. Escrito em 09/12/2026, antes do jogo.

## As 3 linhas
1. NOMINAL: placar exato, minutos e quem marca. Acerta ou erra.
2. APROXIMAÇÃO: chances e faixas. Mede se o raciocínio estava certo, mesmo sem acertar o placar.
3. FATOR HUMANO (P'): ajuste por fase, incentivo (final x PSG), apostas, manipulação.

## As 5 previsões
| # | Quem | Linha | Previsão |
|---|---|---|---|
| 1 | Sounavy | Nominal | 4x2 Palmeiras; 2x1 no intervalo; Maurício, Arias, Flaco, Marlon; 25', 49', 56', 78' (escanteio) |
| 2 | Claude | Nominal | 2x1 Palmeiras; ~30' Flaco, ~55' Sundowns, ~78' Sosa |
| 3 | P1 | Aproximação (chances) | Palmeiras 50% · empate 27% · Sundowns 23% |
| 4 | P2 | Aproximação (faixa) | 2 a 3 gols; 1º gol antes dos 35'; vitória por 1 gol |
| 5 | P' | Fator humano | 48% · 28% · 24%; fim tenso |
(Bolinha 33, 1x1 nos pênaltis, fica como referência cautelosa, fora da conta.)

## O peso do fator humano (decidido pelo Claude)
Tirei 2 pontos do Palmeiras (50 -> 48) e dei 1 ao empate e 1 ao Sundowns.
Por que pequeno: o incentivo da final empurra o Palmeiras (a favor), a motivação do
Sundowns e o cansaço puxam contra; quase se anulam. Manipulação sem indício = peso zero.
Peso maior só com dado: cotação que vira sem notícia, rodízio confirmado.

## Como pontuar depois do jogo
Nominal (1 e 2), máximo 20:
- placar exato 10 · vencedor + saldo certo 6 · só vencedor 4
- total de gols com erro de até 1: 2
- cada minuto de gol com erro de até 10': 1
- cada autor de gol certo: 1
Aproximação P1 e fator P' (3 e 5): nota de Brier, quanto MENOR melhor.
  Soma de (chance dada - o que aconteceu)^2 nos três resultados, aconteceu = 1, resto = 0.
  Ex.: Palmeiras vence -> P1 = (0,50-1)^2 + 0,27^2 + 0,23^2 = 0,375
                          P' = (0,48-1)^2 + 0,28^2 + 0,24^2 = 0,404
  Se P' tiver nota menor que P1, o fator humano ajudou neste jogo.
Faixa P2 (4): 3 perguntas, 1 ponto cada (total de gols, 1º gol antes dos 35', saldo de 1).

## Antítese
Um jogo só não prova nada: sorte pesa demais. O teste vale em série
(10, 20 jogos, mesma régua). O fator humano só mostra valor se, na média,
P' bater P1. Por isso: guardar tudo antes, conferir depois, em arquivo novo.
