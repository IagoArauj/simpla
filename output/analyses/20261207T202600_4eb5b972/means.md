# Comparação das execuções — médias

Médias aritméticas das observações finitas disponíveis, por run e versão. `n` pode variar: as médias entre modelos não necessariamente usam os mesmos documentos. Ausências não são zero. Veja `values.csv` para análises de coortes pareadas.

O nome é o modelo do simplificador; o manifesto preserva os modelos de todos os papéis. A versão `execution` contém recursos por documento, não por ramo.


## bertscore_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.9292 | 0.9327 | 0.0207 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9400 | 0.9399 | 0.0219 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9192 | 0.9193 | 0.0144 |

## bertscore_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.9321 | 0.9354 | 0.0204 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9478 | 0.9497 | 0.0194 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9308 | 0.9319 | 0.0162 |

## bertscore_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.9264 | 0.9304 | 0.0215 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9325 | 0.9327 | 0.0255 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9080 | 0.9073 | 0.0155 |

## brunet

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 11.2131 | 11.2713 | 0.4126 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 11.2930 | 11.2873 | 0.5549 |
| Corpus humano | corpus | original | 154 | 11.3238 | 11.3517 | 0.4865 |
| Corpus humano | corpus | strong | 154 | 11.1609 | 11.2342 | 0.5802 |

## cross_entropy

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.5963 | 0.5888 | 0.0509 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.6213 | 0.6190 | 0.0628 |
| Corpus humano | corpus | original | 154 | 0.6053 | 0.6053 | 0.0616 |
| Corpus humano | corpus | strong | 154 | 0.6363 | 0.6391 | 0.0579 |

## dalechall_adapted

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 10.3143 | 10.3219 | 0.7365 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 9.9532 | 9.8717 | 0.7213 |
| Corpus humano | corpus | original | 154 | 10.7509 | 10.6887 | 0.7755 |
| Corpus humano | corpus | strong | 154 | 9.7439 | 9.6299 | 0.7373 |

## elapsed_time

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 154 | 16.6808 | 13.3960 | 10.0440 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## elapsed_without_backoff

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 154 | 16.6808 | 13.3960 | 10.0440 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## flesch

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 43.2453 | 42.6732 | 10.0537 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 48.9827 | 49.1062 | 9.6764 |
| Corpus humano | corpus | original | 154 | 40.9666 | 40.9006 | 10.1891 |
| Corpus humano | corpus | strong | 154 | 51.9104 | 52.5898 | 9.0546 |

## gunning_fox

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 22.2994 | 22.3191 | 2.2180 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 20.7765 | 20.4243 | 2.4408 |
| Corpus humano | corpus | original | 154 | 22.6612 | 22.2046 | 2.3758 |
| Corpus humano | corpus | strong | 154 | 19.7750 | 19.5957 | 2.0104 |

## hard_conjunctions_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.0164 | 0.0146 | 0.0080 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0139 | 0.0138 | 0.0080 |
| Corpus humano | corpus | original | 154 | 0.0162 | 0.0161 | 0.0078 |
| Corpus humano | corpus | strong | 154 | 0.0116 | 0.0112 | 0.0074 |

## input_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 152 | 4933.3816 | 3768.0000 | 2667.1022 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## llm_calls

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 154 | 2.6883 | 2.0000 | 1.2182 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.6888 | 0.6956 | 0.1459 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.5425 | 0.5442 | 0.2016 |
| Corpus humano | corpus | original | 154 | 0.6571 | 0.6583 | 0.1586 |
| Corpus humano | corpus | strong | 154 | 0.4258 | 0.3970 | 0.1776 |

## lsa_adj_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.7877 | 0.7911 | 0.0423 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.7655 | 0.7639 | 0.0516 |
| Corpus humano | corpus | original | 154 | 0.7872 | 0.7874 | 0.0441 |
| Corpus humano | corpus | strong | 154 | 0.7438 | 0.7421 | 0.0470 |

## lsa_adj_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.0859 | 0.0808 | 0.0397 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0949 | 0.0891 | 0.0339 |
| Corpus humano | corpus | original | 154 | 0.0862 | 0.0809 | 0.0345 |
| Corpus humano | corpus | strong | 154 | 0.0986 | 0.0919 | 0.0314 |

## lsa_givenness_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.8546 | 0.8576 | 0.0297 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.8422 | 0.8416 | 0.0356 |
| Corpus humano | corpus | original | 154 | 0.8562 | 0.8547 | 0.0303 |
| Corpus humano | corpus | strong | 154 | 0.8264 | 0.8263 | 0.0335 |

## lsa_givenness_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.0713 | 0.0648 | 0.0352 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0780 | 0.0729 | 0.0275 |
| Corpus humano | corpus | original | 154 | 0.0711 | 0.0668 | 0.0305 |
| Corpus humano | corpus | strong | 154 | 0.0809 | 0.0783 | 0.0258 |

## medium_long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.0848 | 0.0714 | 0.0768 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0972 | 0.0817 | 0.0864 |
| Corpus humano | corpus | original | 154 | 0.0801 | 0.0732 | 0.0725 |
| Corpus humano | corpus | strong | 154 | 0.1212 | 0.1053 | 0.0894 |

## output_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 152 | 3089.4934 | 2448.5000 | 1781.2747 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## retry_wait_seconds

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 154 | 0.0000 | 0.0000 | 0.0000 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.5473 | 0.5522 | 0.0766 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.5349 | 0.5384 | 0.0863 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.5705 | 0.5748 | 0.0938 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.5023 | 0.5081 | 0.0694 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.4582 | 0.4628 | 0.0676 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.5628 | 0.5744 | 0.0901 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_multi_reference

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 36.1130 | 35.8719 | 4.5320 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_natural

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 34.3544 | 34.2428 | 5.3987 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_strong

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 37.3336 | 37.4414 | 4.0976 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## simple_word_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 0.7089 | 0.7067 | 0.0563 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.7575 | 0.7600 | 0.0579 |
| Corpus humano | corpus | original | 154 | 0.6921 | 0.6931 | 0.0544 |
| Corpus humano | corpus | strong | 154 | 0.7638 | 0.7697 | 0.0623 |

## text_length

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | aggressive | 154 | 1941.2532 | 1964.5000 | 563.5662 |
| openai/gpt-oss-120b | cacb6283-a8b6-4a40-83a3-72e61bc07de8 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 1873.2922 | 1711.5000 | 708.1285 |
| Corpus humano | corpus | original | 154 | 2212.6429 | 2121.0000 | 758.2369 |
| Corpus humano | corpus | strong | 154 | 1624.8117 | 1603.5000 | 571.6988 |
