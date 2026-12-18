# Comparação das execuções — médias

Médias aritméticas das observações finitas disponíveis, por run e versão. `n` pode variar: as médias entre modelos não necessariamente usam os mesmos documentos. Ausências não são zero. Veja `values.csv` para análises de coortes pareadas.

O nome é o modelo do simplificador; o manifesto preserva os modelos de todos os papéis. A versão `execution` contém recursos por documento, não por ramo.


## bertscore_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.9004 | 0.8991 | 0.0195 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9400 | 0.9399 | 0.0219 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9192 | 0.9193 | 0.0144 |

## bertscore_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.9103 | 0.9102 | 0.0182 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9478 | 0.9497 | 0.0194 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9308 | 0.9319 | 0.0162 |

## bertscore_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.8907 | 0.8874 | 0.0217 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9325 | 0.9327 | 0.0255 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9080 | 0.9073 | 0.0155 |

## brunet

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 10.9809 | 11.0193 | 0.5943 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 11.2930 | 11.2873 | 0.5549 |
| Corpus humano | corpus | original | 154 | 11.3238 | 11.3517 | 0.4865 |
| Corpus humano | corpus | strong | 154 | 11.1609 | 11.2342 | 0.5802 |

## cross_entropy

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.6222 | 0.6184 | 0.0597 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.6213 | 0.6190 | 0.0628 |
| Corpus humano | corpus | original | 154 | 0.6053 | 0.6053 | 0.0616 |
| Corpus humano | corpus | strong | 154 | 0.6363 | 0.6391 | 0.0579 |

## dalechall_adapted

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 9.9775 | 9.9020 | 0.8389 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 9.9532 | 9.8717 | 0.7213 |
| Corpus humano | corpus | original | 154 | 10.7509 | 10.6887 | 0.7755 |
| Corpus humano | corpus | strong | 154 | 9.7439 | 9.6299 | 0.7373 |

## elapsed_time

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 154 | 27.3923 | 25.4789 | 9.9691 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## elapsed_without_backoff

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 154 | 27.3923 | 25.4789 | 9.9691 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## flesch

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 49.1031 | 50.4592 | 13.8721 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 48.9827 | 49.1062 | 9.6764 |
| Corpus humano | corpus | original | 154 | 40.9666 | 40.9006 | 10.1891 |
| Corpus humano | corpus | strong | 154 | 51.9104 | 52.5898 | 9.0546 |

## gunning_fox

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 20.3892 | 20.3309 | 2.3131 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 20.7765 | 20.4243 | 2.4408 |
| Corpus humano | corpus | original | 154 | 22.6612 | 22.2046 | 2.3758 |
| Corpus humano | corpus | strong | 154 | 19.7750 | 19.5957 | 2.0104 |

## hard_conjunctions_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.0176 | 0.0176 | 0.0096 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0139 | 0.0138 | 0.0080 |
| Corpus humano | corpus | original | 154 | 0.0162 | 0.0161 | 0.0078 |
| Corpus humano | corpus | strong | 154 | 0.0116 | 0.0112 | 0.0074 |

## input_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 154 | 1365.5779 | 1347.0000 | 214.3486 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## llm_calls

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 154 | 1.0000 | 1.0000 | 0.0000 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.5648 | 0.5670 | 0.1632 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.5425 | 0.5442 | 0.2016 |
| Corpus humano | corpus | original | 154 | 0.6571 | 0.6583 | 0.1586 |
| Corpus humano | corpus | strong | 154 | 0.4258 | 0.3970 | 0.1776 |

## lsa_adj_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.7735 | 0.7804 | 0.0578 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.7655 | 0.7639 | 0.0516 |
| Corpus humano | corpus | original | 154 | 0.7872 | 0.7874 | 0.0441 |
| Corpus humano | corpus | strong | 154 | 0.7438 | 0.7421 | 0.0470 |

## lsa_adj_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.0872 | 0.0738 | 0.0505 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0949 | 0.0891 | 0.0339 |
| Corpus humano | corpus | original | 154 | 0.0862 | 0.0809 | 0.0345 |
| Corpus humano | corpus | strong | 154 | 0.0986 | 0.0919 | 0.0314 |

## lsa_givenness_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.8439 | 0.8530 | 0.0392 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.8422 | 0.8416 | 0.0356 |
| Corpus humano | corpus | original | 154 | 0.8562 | 0.8547 | 0.0303 |
| Corpus humano | corpus | strong | 154 | 0.8264 | 0.8263 | 0.0335 |

## lsa_givenness_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.0740 | 0.0631 | 0.0428 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0780 | 0.0729 | 0.0275 |
| Corpus humano | corpus | original | 154 | 0.0711 | 0.0668 | 0.0305 |
| Corpus humano | corpus | strong | 154 | 0.0809 | 0.0783 | 0.0258 |

## medium_long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.1132 | 0.1017 | 0.0869 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0972 | 0.0817 | 0.0864 |
| Corpus humano | corpus | original | 154 | 0.0801 | 0.0732 | 0.0725 |
| Corpus humano | corpus | strong | 154 | 0.1212 | 0.1053 | 0.0894 |

## output_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 154 | 1020.8052 | 988.0000 | 281.2454 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## retry_wait_seconds

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 154 | 0.0000 | 0.0000 | 0.0000 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.4183 | 0.4192 | 0.0830 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.4629 | 0.4687 | 0.0788 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.3935 | 0.3958 | 0.1074 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.3948 | 0.3937 | 0.0754 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.4043 | 0.3984 | 0.0623 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.3955 | 0.3896 | 0.1046 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_multi_reference

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 30.8478 | 30.6471 | 5.0254 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_natural

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 28.7125 | 28.2799 | 5.9179 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_strong

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 32.5041 | 32.4313 | 4.4930 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## simple_word_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 0.7244 | 0.7282 | 0.0668 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.7575 | 0.7600 | 0.0579 |
| Corpus humano | corpus | original | 154 | 0.6921 | 0.6931 | 0.0544 |
| Corpus humano | corpus | strong | 154 | 0.7638 | 0.7697 | 0.0623 |

## text_length

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | aggressive | 154 | 1483.5130 | 1433.5000 | 435.1594 |
| qwen/qwen3-32b | 4e95b0c1-9c95-4cac-9b04-74402060c2cb | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 1873.2922 | 1711.5000 | 708.1285 |
| Corpus humano | corpus | original | 154 | 2212.6429 | 2121.0000 | 758.2369 |
| Corpus humano | corpus | strong | 154 | 1624.8117 | 1603.5000 | 571.6988 |
