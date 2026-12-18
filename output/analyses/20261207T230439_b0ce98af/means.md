# Comparação das execuções — médias

Médias aritméticas das observações finitas disponíveis, por run e versão. `n` pode variar: as médias entre modelos não necessariamente usam os mesmos documentos. Ausências não são zero. Veja `values.csv` para análises de coortes pareadas.

O nome é o modelo do simplificador; o manifesto preserva os modelos de todos os papéis. A versão `execution` contém recursos por documento, não por ramo.


## bertscore_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.9400 | 0.9399 | 0.0219 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9192 | 0.9193 | 0.0144 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.9245 | 0.9276 | 0.0225 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## bertscore_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.9478 | 0.9497 | 0.0194 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9308 | 0.9319 | 0.0162 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.9296 | 0.9338 | 0.0216 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## bertscore_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.9325 | 0.9327 | 0.0255 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9080 | 0.9073 | 0.0155 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.9195 | 0.9229 | 0.0242 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## brunet

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 11.2930 | 11.2873 | 0.5549 |
| Corpus humano | corpus | original | 154 | 11.3238 | 11.3517 | 0.4865 |
| Corpus humano | corpus | strong | 154 | 11.1609 | 11.2342 | 0.5802 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 11.1252 | 11.1352 | 0.4579 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## cross_entropy

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.6213 | 0.6190 | 0.0628 |
| Corpus humano | corpus | original | 154 | 0.6053 | 0.6053 | 0.0616 |
| Corpus humano | corpus | strong | 154 | 0.6363 | 0.6391 | 0.0579 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.6111 | 0.6114 | 0.0518 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## dalechall_adapted

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 9.9532 | 9.8717 | 0.7213 |
| Corpus humano | corpus | original | 154 | 10.7509 | 10.6887 | 0.7755 |
| Corpus humano | corpus | strong | 154 | 9.7439 | 9.6299 | 0.7373 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 10.4009 | 10.2852 | 0.7704 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## elapsed_time

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 154 | 23.6811 | 23.4559 | 8.4863 |

## elapsed_without_backoff

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 154 | 23.6811 | 23.4559 | 8.4863 |

## flesch

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 48.9827 | 49.1062 | 9.6764 |
| Corpus humano | corpus | original | 154 | 40.9666 | 40.9006 | 10.1891 |
| Corpus humano | corpus | strong | 154 | 51.9104 | 52.5898 | 9.0546 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 43.8929 | 44.3682 | 10.4365 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## gunning_fox

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 20.7765 | 20.4243 | 2.4408 |
| Corpus humano | corpus | original | 154 | 22.6612 | 22.2046 | 2.3758 |
| Corpus humano | corpus | strong | 154 | 19.7750 | 19.5957 | 2.0104 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 21.8030 | 21.7916 | 2.2735 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## hard_conjunctions_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.0139 | 0.0138 | 0.0080 |
| Corpus humano | corpus | original | 154 | 0.0162 | 0.0161 | 0.0078 |
| Corpus humano | corpus | strong | 154 | 0.0116 | 0.0112 | 0.0074 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.0146 | 0.0134 | 0.0078 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## input_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 151 | 3979.8146 | 4005.0000 | 526.7415 |

## llm_calls

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 154 | 1.9740 | 2.0000 | 0.1596 |

## long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.5425 | 0.5442 | 0.2016 |
| Corpus humano | corpus | original | 154 | 0.6571 | 0.6583 | 0.1586 |
| Corpus humano | corpus | strong | 154 | 0.4258 | 0.3970 | 0.1776 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.6111 | 0.5941 | 0.1723 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## lsa_adj_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.7655 | 0.7639 | 0.0516 |
| Corpus humano | corpus | original | 154 | 0.7872 | 0.7874 | 0.0441 |
| Corpus humano | corpus | strong | 154 | 0.7438 | 0.7421 | 0.0470 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.7671 | 0.7695 | 0.0492 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## lsa_adj_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.0949 | 0.0891 | 0.0339 |
| Corpus humano | corpus | original | 154 | 0.0862 | 0.0809 | 0.0345 |
| Corpus humano | corpus | strong | 154 | 0.0986 | 0.0919 | 0.0314 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.0888 | 0.0823 | 0.0368 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## lsa_givenness_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.8422 | 0.8416 | 0.0356 |
| Corpus humano | corpus | original | 154 | 0.8562 | 0.8547 | 0.0303 |
| Corpus humano | corpus | strong | 154 | 0.8264 | 0.8263 | 0.0335 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.8392 | 0.8464 | 0.0358 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## lsa_givenness_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.0780 | 0.0729 | 0.0275 |
| Corpus humano | corpus | original | 154 | 0.0711 | 0.0668 | 0.0305 |
| Corpus humano | corpus | strong | 154 | 0.0809 | 0.0783 | 0.0258 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.0749 | 0.0685 | 0.0348 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## medium_long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.0972 | 0.0817 | 0.0864 |
| Corpus humano | corpus | original | 154 | 0.0801 | 0.0732 | 0.0725 |
| Corpus humano | corpus | strong | 154 | 0.1212 | 0.1053 | 0.0894 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.1005 | 0.0909 | 0.0869 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## output_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 151 | 3615.7616 | 3586.0000 | 849.3984 |

## retry_wait_seconds

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 154 | 0.0000 | 0.0000 | 0.0000 |

## rouge_l_natural_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.5404 | 0.5347 | 0.0905 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## rouge_l_natural_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.5487 | 0.5568 | 0.0882 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## rouge_l_natural_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.5430 | 0.5558 | 0.1133 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## rouge_l_strong_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.4985 | 0.4980 | 0.0797 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## rouge_l_strong_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.4714 | 0.4635 | 0.0676 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## rouge_l_strong_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.5373 | 0.5546 | 0.1105 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## sari_multi_reference

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 35.8877 | 36.0974 | 4.9774 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## sari_natural

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 34.0297 | 34.5298 | 5.7479 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## sari_strong

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 37.2054 | 37.2610 | 4.6244 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## simple_word_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 0.7575 | 0.7600 | 0.0579 |
| Corpus humano | corpus | original | 154 | 0.6921 | 0.6931 | 0.0544 |
| Corpus humano | corpus | strong | 154 | 0.7638 | 0.7697 | 0.0623 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 0.6948 | 0.6982 | 0.0574 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |

## text_length

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| Corpus humano | corpus | natural | 154 | 1873.2922 | 1711.5000 | 708.1285 |
| Corpus humano | corpus | original | 154 | 2212.6429 | 2121.0000 | 758.2369 |
| Corpus humano | corpus | strong | 154 | 1624.8117 | 1603.5000 | 571.6988 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | aggressive | 150 | 1807.9333 | 1785.5000 | 562.5958 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | execution | 0 | — | — | — |
