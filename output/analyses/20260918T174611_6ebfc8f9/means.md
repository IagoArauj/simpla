# Comparação das execuções — médias

Médias aritméticas das observações finitas disponíveis, por run e versão. `n` pode variar: as médias entre modelos não necessariamente usam os mesmos documentos. Ausências não são zero. Veja `values.csv` para análises de coortes pareadas.

O nome é o modelo do simplificador; o manifesto preserva os modelos de todos os papéis. A versão `execution` contém recursos por documento, não por ramo.


## bertscore_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.9152 | 0.9155 | 0.0211 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.9235 | 0.9250 | 0.0222 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.9295 | 0.9309 | 0.0250 |
| Corpus humano | corpus | natural | 154 | 0.9400 | 0.9399 | 0.0219 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9192 | 0.9193 | 0.0144 |

## bertscore_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.9218 | 0.9210 | 0.0199 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.9287 | 0.9300 | 0.0213 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.9347 | 0.9379 | 0.0234 |
| Corpus humano | corpus | natural | 154 | 0.9478 | 0.9497 | 0.0194 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9308 | 0.9319 | 0.0162 |

## bertscore_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.9088 | 0.9089 | 0.0230 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.9184 | 0.9186 | 0.0240 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.9245 | 0.9237 | 0.0273 |
| Corpus humano | corpus | natural | 154 | 0.9325 | 0.9327 | 0.0255 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9080 | 0.9073 | 0.0155 |

## brunet

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 11.1135 | 11.0906 | 0.4527 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 11.0487 | 11.0408 | 0.4589 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 10.9918 | 11.0174 | 0.4889 |
| Corpus humano | corpus | natural | 154 | 11.2930 | 11.2873 | 0.5549 |
| Corpus humano | corpus | original | 154 | 11.3238 | 11.3517 | 0.4865 |
| Corpus humano | corpus | strong | 154 | 11.1609 | 11.2342 | 0.5802 |

## cross_entropy

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.6315 | 0.6270 | 0.0595 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.6209 | 0.6204 | 0.0655 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.6106 | 0.6016 | 0.0600 |
| Corpus humano | corpus | natural | 154 | 0.6213 | 0.6190 | 0.0628 |
| Corpus humano | corpus | original | 154 | 0.6053 | 0.6053 | 0.0616 |
| Corpus humano | corpus | strong | 154 | 0.6363 | 0.6391 | 0.0579 |

## dalechall_adapted

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 10.0249 | 9.9390 | 0.7744 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 10.4907 | 10.4592 | 0.7887 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 10.7086 | 10.7195 | 0.8185 |
| Corpus humano | corpus | natural | 154 | 9.9532 | 9.8717 | 0.7213 |
| Corpus humano | corpus | original | 154 | 10.7509 | 10.6887 | 0.7755 |
| Corpus humano | corpus | strong | 154 | 9.7439 | 9.6299 | 0.7373 |

## elapsed_time

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 154 | 364.2348 | 291.0729 | 264.9789 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## flesch

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 48.3727 | 47.5057 | 9.8096 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 41.5404 | 41.7332 | 10.9583 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 38.2911 | 38.5117 | 11.2243 |
| Corpus humano | corpus | natural | 154 | 48.9827 | 49.1062 | 9.6764 |
| Corpus humano | corpus | original | 154 | 40.9666 | 40.9006 | 10.1891 |
| Corpus humano | corpus | strong | 154 | 51.9104 | 52.5898 | 9.0546 |

## gunning_fox

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 20.2768 | 20.5158 | 2.1683 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 21.8620 | 21.9123 | 2.3480 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 22.5805 | 22.5498 | 2.3311 |
| Corpus humano | corpus | natural | 154 | 20.7765 | 20.4243 | 2.4408 |
| Corpus humano | corpus | original | 154 | 22.6612 | 22.2046 | 2.3758 |
| Corpus humano | corpus | strong | 154 | 19.7750 | 19.5957 | 2.0104 |

## hard_conjunctions_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.0156 | 0.0151 | 0.0083 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.0146 | 0.0149 | 0.0082 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.0145 | 0.0143 | 0.0072 |
| Corpus humano | corpus | natural | 154 | 0.0139 | 0.0138 | 0.0080 |
| Corpus humano | corpus | original | 154 | 0.0162 | 0.0161 | 0.0078 |
| Corpus humano | corpus | strong | 154 | 0.0116 | 0.0112 | 0.0074 |

## input_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 111 | 28194.9189 | 26860.0000 | 8749.5405 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## llm_calls

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 154 | 9.7143 | 10.0000 | 3.0330 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4711 | 0.4706 | 0.1747 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5414 | 0.5385 | 0.1943 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5691 | 0.5714 | 0.1840 |
| Corpus humano | corpus | natural | 154 | 0.5425 | 0.5442 | 0.2016 |
| Corpus humano | corpus | original | 154 | 0.6571 | 0.6583 | 0.1586 |
| Corpus humano | corpus | strong | 154 | 0.4258 | 0.3970 | 0.1776 |

## lsa_adj_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.7521 | 0.7641 | 0.0661 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.7590 | 0.7589 | 0.0539 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.7611 | 0.7665 | 0.0510 |
| Corpus humano | corpus | natural | 154 | 0.7655 | 0.7639 | 0.0516 |
| Corpus humano | corpus | original | 154 | 0.7872 | 0.7874 | 0.0441 |
| Corpus humano | corpus | strong | 154 | 0.7438 | 0.7421 | 0.0470 |

## lsa_adj_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.0941 | 0.0834 | 0.0514 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.0895 | 0.0840 | 0.0416 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.0877 | 0.0806 | 0.0414 |
| Corpus humano | corpus | natural | 154 | 0.0949 | 0.0891 | 0.0339 |
| Corpus humano | corpus | original | 154 | 0.0862 | 0.0809 | 0.0345 |
| Corpus humano | corpus | strong | 154 | 0.0986 | 0.0919 | 0.0314 |

## lsa_givenness_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.8315 | 0.8374 | 0.0428 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.8352 | 0.8372 | 0.0364 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.8369 | 0.8419 | 0.0342 |
| Corpus humano | corpus | natural | 154 | 0.8422 | 0.8416 | 0.0356 |
| Corpus humano | corpus | original | 154 | 0.8562 | 0.8547 | 0.0303 |
| Corpus humano | corpus | strong | 154 | 0.8264 | 0.8263 | 0.0335 |

## lsa_givenness_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.0781 | 0.0704 | 0.0458 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.0714 | 0.0668 | 0.0339 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.0719 | 0.0632 | 0.0366 |
| Corpus humano | corpus | natural | 154 | 0.0780 | 0.0729 | 0.0275 |
| Corpus humano | corpus | original | 154 | 0.0711 | 0.0668 | 0.0305 |
| Corpus humano | corpus | strong | 154 | 0.0809 | 0.0783 | 0.0258 |

## medium_long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.1142 | 0.1111 | 0.0754 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.1115 | 0.1035 | 0.0828 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.1050 | 0.0955 | 0.0874 |
| Corpus humano | corpus | natural | 154 | 0.0972 | 0.0817 | 0.0864 |
| Corpus humano | corpus | original | 154 | 0.0801 | 0.0732 | 0.0725 |
| Corpus humano | corpus | strong | 154 | 0.1212 | 0.1053 | 0.0894 |

## output_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 111 | 14932.7748 | 13683.0000 | 6999.1625 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4868 | 0.4821 | 0.0956 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5225 | 0.5240 | 0.0911 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5441 | 0.5523 | 0.0991 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.5028 | 0.5037 | 0.0974 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5341 | 0.5327 | 0.0924 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5584 | 0.5479 | 0.0965 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4834 | 0.4821 | 0.1150 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5228 | 0.5236 | 0.1164 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5435 | 0.5447 | 0.1277 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4536 | 0.4468 | 0.0869 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.4855 | 0.4921 | 0.0891 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5030 | 0.5070 | 0.0946 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4359 | 0.4313 | 0.0799 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.4621 | 0.4673 | 0.0819 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.4804 | 0.4808 | 0.0832 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4818 | 0.4813 | 0.1118 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5195 | 0.5217 | 0.1160 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5366 | 0.5385 | 0.1242 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_multi_reference

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 34.1879 | 33.7090 | 5.1376 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 34.8819 | 34.8616 | 4.9396 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 35.0702 | 35.2121 | 5.1812 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_natural

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 32.2599 | 31.4432 | 5.9666 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 32.9751 | 32.9510 | 5.8152 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 33.2400 | 33.4981 | 6.0784 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_strong

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 35.5616 | 35.4836 | 4.6580 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 36.2783 | 35.7600 | 4.4872 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 36.4744 | 36.4621 | 4.6835 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## simple_word_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.7117 | 0.7168 | 0.0600 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.6837 | 0.6847 | 0.0591 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.6700 | 0.6721 | 0.0600 |
| Corpus humano | corpus | natural | 154 | 0.7575 | 0.7600 | 0.0579 |
| Corpus humano | corpus | original | 154 | 0.6921 | 0.6931 | 0.0544 |
| Corpus humano | corpus | strong | 154 | 0.7638 | 0.7697 | 0.0623 |

## text_length

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 1690.6531 | 1656.0000 | 459.0347 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 1765.8231 | 1731.0000 | 531.5523 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 1767.2808 | 1761.5000 | 543.0486 |
| Corpus humano | corpus | natural | 154 | 1873.2922 | 1711.5000 | 708.1285 |
| Corpus humano | corpus | original | 154 | 2212.6429 | 2121.0000 | 758.2369 |
| Corpus humano | corpus | strong | 154 | 1624.8117 | 1603.5000 | 571.6988 |
