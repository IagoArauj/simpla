# Legibilidade e alterações factuais

Recorte factual conservador: P01 (quantidades), P02 (datas) e P05 (entidades). Uma melhora é estrita, relativa a C00. Índices de superfície não atestam fidelidade factual.

| Grupo | n | Flesch ↑ | Gunning Fog ↓ | Dale–Chall ↓ | Palavras simples ↑ | Sentenças longas ↓ | ≥ 1 melhora | ≥ 1 e F1 não caiu |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P01–P08 | 501 | 90 | 105 | 148 | 106 | 158 | 214 | 14 |
| P02 | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P08 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P06 | 20 | 13 | 17 | 16 | 6 | 8 | 20 | 3 |
| P03 | 101 | 0 | 0 | 0 | 0 | 3 | 3 | 0 |
| P04 | 12 | 9 | 0 | 9 | 9 | 0 | 9 | 1 |
| P05 | 69 | 7 | 7 | 23 | 24 | 0 | 28 | 5 |
| P01 | 94 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P07 | 154 | 61 | 81 | 100 | 67 | 147 | 154 | 5 |
| P01+P02+P05 | 202 | 7 | 7 | 23 | 24 | 0 | 28 | 5 |
| C01 | 154 | 4 | 4 | 0 | 4 | 21 | 28 | 28 |
| C02 | 154 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C03 | 154 | 59 | 58 | 44 | 62 | 52 | 113 | 9 |

Cada coluna conta variantes, não pontos. Uma mesma alteração pode melhorar um índice e piorar outro. Os controles C01–C03 aparecem separadamente. `gunning_fox` é a chave do NILC-Metrix para Gunning Fog.

## Exemplos factuais com melhora em pelo menos um índice

- 10-P05 vs. 10-C00: flesch: +0.0001, gunning_fox: -0.03949, dalechall_adapted: -0.09117, simple_word_ratio: +0.00872; Δ F1 +0.0002878.
- 116-P05 vs. 116-C00: flesch: +0.02497, gunning_fox: -0.04055, dalechall_adapted: -0.09011, simple_word_ratio: +0.00905; Δ F1 +0.0005676.
- 40-P05 vs. 40-C00: dalechall_adapted: -0.05483, simple_word_ratio: +0.00578; Δ F1 +0.0000145.
- 158-P05 vs. 158-C00: dalechall_adapted: -0.05464, simple_word_ratio: +0.00606; Δ F1 +0.0022374.
- 160-P05 vs. 160-C00: flesch: +0.37852, gunning_fox: -0.08948; Δ F1 +0.0000000.
