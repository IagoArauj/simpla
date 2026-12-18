# Comparação das execuções — médias

Médias aritméticas das observações finitas disponíveis, por run e versão. `n` pode variar: as médias entre modelos não necessariamente usam os mesmos documentos. Ausências não são zero. Veja `values.csv` para análises de coortes pareadas.

O nome é o modelo do simplificador; o manifesto preserva os modelos de todos os papéis. A versão `execution` contém recursos por documento, não por ramo.


## bertscore_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.9257 | 0.9314 | 0.0240 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.9358 | 0.9381 | 0.0231 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.9487 | 0.9528 | 0.0224 |
| Corpus humano | corpus | natural | 154 | 0.9400 | 0.9399 | 0.0219 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9192 | 0.9193 | 0.0144 |

## bertscore_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.9307 | 0.9356 | 0.0232 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.9392 | 0.9425 | 0.0227 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.9515 | 0.9556 | 0.0217 |
| Corpus humano | corpus | natural | 154 | 0.9478 | 0.9497 | 0.0194 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9308 | 0.9319 | 0.0162 |

## bertscore_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.9209 | 0.9242 | 0.0256 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.9325 | 0.9355 | 0.0240 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.9460 | 0.9496 | 0.0235 |
| Corpus humano | corpus | natural | 154 | 0.9325 | 0.9327 | 0.0255 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9080 | 0.9073 | 0.0155 |

## brunet

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 11.1398 | 11.1536 | 0.4789 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 11.1308 | 11.1923 | 0.4376 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 11.1958 | 11.2860 | 0.4480 |
| Corpus humano | corpus | natural | 154 | 11.2930 | 11.2873 | 0.5549 |
| Corpus humano | corpus | original | 154 | 11.3238 | 11.3517 | 0.4865 |
| Corpus humano | corpus | strong | 154 | 11.1609 | 11.2342 | 0.5802 |

## cross_entropy

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.6084 | 0.6031 | 0.0509 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.5939 | 0.5911 | 0.0538 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.5998 | 0.6007 | 0.0541 |
| Corpus humano | corpus | natural | 154 | 0.6213 | 0.6190 | 0.0628 |
| Corpus humano | corpus | original | 154 | 0.6053 | 0.6053 | 0.0616 |
| Corpus humano | corpus | strong | 154 | 0.6363 | 0.6391 | 0.0579 |

## dalechall_adapted

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 10.3526 | 10.3031 | 0.7560 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 10.6615 | 10.6134 | 0.7622 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 10.7171 | 10.7189 | 0.8029 |
| Corpus humano | corpus | natural | 154 | 9.9532 | 9.8717 | 0.7213 |
| Corpus humano | corpus | original | 154 | 10.7509 | 10.6887 | 0.7755 |
| Corpus humano | corpus | strong | 154 | 9.7439 | 9.6299 | 0.7373 |

## elapsed_time

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 154 | 178.5146 | 153.0348 | 107.5292 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## elapsed_without_backoff

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 154 | 178.5146 | 153.0348 | 107.5292 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## flesch

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 43.7293 | 43.7113 | 10.6019 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 38.4488 | 38.7125 | 10.5383 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 38.9659 | 39.1781 | 10.1023 |
| Corpus humano | corpus | natural | 154 | 48.9827 | 49.1062 | 9.6764 |
| Corpus humano | corpus | original | 154 | 40.9666 | 40.9006 | 10.1891 |
| Corpus humano | corpus | strong | 154 | 51.9104 | 52.5898 | 9.0546 |

## gunning_fox

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 21.7768 | 21.7082 | 2.2684 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 23.1349 | 22.9801 | 2.2084 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 22.8701 | 22.7012 | 2.1235 |
| Corpus humano | corpus | natural | 154 | 20.7765 | 20.4243 | 2.4408 |
| Corpus humano | corpus | original | 154 | 22.6612 | 22.2046 | 2.3758 |
| Corpus humano | corpus | strong | 154 | 19.7750 | 19.5957 | 2.0104 |

## hard_conjunctions_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.0151 | 0.0144 | 0.0082 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.0152 | 0.0141 | 0.0077 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.0148 | 0.0138 | 0.0073 |
| Corpus humano | corpus | natural | 154 | 0.0139 | 0.0138 | 0.0080 |
| Corpus humano | corpus | original | 154 | 0.0162 | 0.0161 | 0.0078 |
| Corpus humano | corpus | strong | 154 | 0.0116 | 0.0112 | 0.0074 |

## input_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 148 | 23854.0135 | 21248.5000 | 9120.1300 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## llm_calls

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 154 | 9.3182 | 9.0000 | 2.9742 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.6185 | 0.6471 | 0.1598 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.6902 | 0.6875 | 0.1615 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.6569 | 0.6667 | 0.1572 |
| Corpus humano | corpus | natural | 154 | 0.5425 | 0.5442 | 0.2016 |
| Corpus humano | corpus | original | 154 | 0.6571 | 0.6583 | 0.1586 |
| Corpus humano | corpus | strong | 154 | 0.4258 | 0.3970 | 0.1776 |

## lsa_adj_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.7681 | 0.7739 | 0.0505 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.7802 | 0.7875 | 0.0449 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.7764 | 0.7763 | 0.0465 |
| Corpus humano | corpus | natural | 154 | 0.7655 | 0.7639 | 0.0516 |
| Corpus humano | corpus | original | 154 | 0.7872 | 0.7874 | 0.0441 |
| Corpus humano | corpus | strong | 154 | 0.7438 | 0.7421 | 0.0470 |

## lsa_adj_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.0952 | 0.0829 | 0.0451 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.0838 | 0.0763 | 0.0384 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.0890 | 0.0785 | 0.0412 |
| Corpus humano | corpus | natural | 154 | 0.0949 | 0.0891 | 0.0339 |
| Corpus humano | corpus | original | 154 | 0.0862 | 0.0809 | 0.0345 |
| Corpus humano | corpus | strong | 154 | 0.0986 | 0.0919 | 0.0314 |

## lsa_givenness_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.8394 | 0.8417 | 0.0359 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.8485 | 0.8514 | 0.0329 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.8468 | 0.8499 | 0.0340 |
| Corpus humano | corpus | natural | 154 | 0.8422 | 0.8416 | 0.0356 |
| Corpus humano | corpus | original | 154 | 0.8562 | 0.8547 | 0.0303 |
| Corpus humano | corpus | strong | 154 | 0.8264 | 0.8263 | 0.0335 |

## lsa_givenness_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.0787 | 0.0714 | 0.0387 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.0692 | 0.0662 | 0.0304 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.0734 | 0.0648 | 0.0371 |
| Corpus humano | corpus | natural | 154 | 0.0780 | 0.0729 | 0.0275 |
| Corpus humano | corpus | original | 154 | 0.0711 | 0.0668 | 0.0305 |
| Corpus humano | corpus | strong | 154 | 0.0809 | 0.0783 | 0.0258 |

## medium_long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.0935 | 0.0833 | 0.0781 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.0771 | 0.0667 | 0.0749 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.0795 | 0.0714 | 0.0681 |
| Corpus humano | corpus | natural | 154 | 0.0972 | 0.0817 | 0.0864 |
| Corpus humano | corpus | original | 154 | 0.0801 | 0.0732 | 0.0725 |
| Corpus humano | corpus | strong | 154 | 0.1212 | 0.1053 | 0.0894 |

## output_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 148 | 14012.8716 | 12883.0000 | 5211.2163 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## retry_wait_seconds

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 154 | 0.0000 | 0.0000 | 0.0000 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.5336 | 0.5403 | 0.0939 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.5714 | 0.5743 | 0.0884 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.6266 | 0.6312 | 0.0843 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.5394 | 0.5510 | 0.0901 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.5669 | 0.5756 | 0.0891 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.6104 | 0.6166 | 0.0965 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.5400 | 0.5662 | 0.1226 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.5862 | 0.5928 | 0.1121 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.6540 | 0.6636 | 0.1001 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.4928 | 0.4945 | 0.0866 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.5239 | 0.5133 | 0.0826 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.5713 | 0.5698 | 0.0770 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.4636 | 0.4590 | 0.0726 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.4844 | 0.4856 | 0.0727 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.5189 | 0.5282 | 0.0723 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.5346 | 0.5559 | 0.1200 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.5769 | 0.5811 | 0.1093 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.6417 | 0.6623 | 0.1003 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_multi_reference

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 35.7165 | 36.1065 | 4.9563 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 36.3989 | 36.2978 | 4.5362 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 38.2879 | 38.2430 | 4.5047 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_natural

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 33.8159 | 33.8790 | 5.7755 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 34.7143 | 34.7419 | 5.4544 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 36.6952 | 36.3101 | 5.3817 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_strong

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 37.0073 | 37.4402 | 4.5573 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 37.5815 | 38.0668 | 4.0745 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 39.3625 | 39.2441 | 4.1238 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## simple_word_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 0.6987 | 0.6967 | 0.0580 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 0.6834 | 0.6875 | 0.0583 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 0.6801 | 0.6813 | 0.0601 |
| Corpus humano | corpus | natural | 154 | 0.7575 | 0.7600 | 0.0579 |
| Corpus humano | corpus | original | 154 | 0.6921 | 0.6931 | 0.0544 |
| Corpus humano | corpus | strong | 154 | 0.7638 | 0.7697 | 0.0623 |

## text_length

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | aggressive | 151 | 1814.8477 | 1816.0000 | 540.8697 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | execution | 0 | — | — | — |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | moderate | 151 | 1908.1060 | 1925.0000 | 565.9580 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | simple | 150 | 1999.5133 | 1995.5000 | 630.5398 |
| Corpus humano | corpus | natural | 154 | 1873.2922 | 1711.5000 | 708.1285 |
| Corpus humano | corpus | original | 154 | 2212.6429 | 2121.0000 | 758.2369 |
| Corpus humano | corpus | strong | 154 | 1624.8117 | 1603.5000 | 571.6988 |
