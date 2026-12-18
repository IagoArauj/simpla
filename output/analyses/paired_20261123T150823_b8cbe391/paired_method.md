# Single-Agent × SIMPLA — comparação pareada

Δ = Multi − Single. Os mesmos IDs entram nas duas médias de cada linha.
`higher` favorece Δ positivo, `lower` favorece Δ negativo. Para BERTScore F1,
“melhoria” significa maior similaridade ao original, não necessariamente melhor qualidade.
SARI usa as referências Natural e Strong conjuntamente.

- `main`: inclui ramos tecnicamente válidos encerrados por limite de revisão.
  `approved_only`: condicionada à aprovação do avaliador, sujeita a viés de seleção.
- `n_single_valid` e `n_multi_valid`: cobertura válida por métrica antes do filtro;
  `n_multi_eligible`: após o filtro; `n_pairs`: interseção. Sem imputação de falhas.
- Wilcoxon bilateral (`wilcox`, `auto`): H0 de simetria dos deltas em torno de zero.
  Zeros exatos não recebem postos; empates absolutos recebem postos médios.
  Grupos vazios ou só com zeros não têm teste nem efeito estimado.
- Para avaliar simetria, examine os boxplots e `bowley_skew` (assimetria quartílica,
  indefinida quando Q1=Q3). Assimetria forte enfraquece a interpretação do Wilcoxon
  como teste de localização; a medida descritiva não certifica simetria.
  `p_sign_raw` é um teste binomial bilateral exploratório, não corrigido, de
  equiprobabilidade de sinais entre deltas não nulos; testa outra hipótese.
- Holm controla o erro familiar entre os modelos com teste válido em cada
  (análise, nível, métrica), não globalmente entre métricas, níveis ou análises.
- IC 95% percentil, 10.000 reamostragens por documento, semente 2026.
  Os ICs são dos estimadores média/mediana, não de W, e não são simultâneos.
  Amostras constantes (incluindo n=1) têm intervalo degenerado, sem evidência
  de precisão populacional; o bootstrap pressupõe documentos independentes.
- `rank_biserial` usa postos dos |Δ| não nulos; o sinal segue Δ bruto,
  independentemente da direção favorável. Todos os percentuais incluem empates.
