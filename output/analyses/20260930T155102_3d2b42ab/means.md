# Comparação das execuções — médias

Médias aritméticas das observações finitas disponíveis, por run e versão. `n` pode variar: as médias entre modelos não necessariamente usam os mesmos documentos. Ausências não são zero. Veja `values.csv` para análises de coortes pareadas.

O nome é o modelo do simplificador; o manifesto preserva os modelos de todos os papéis. A versão `execution` contém recursos por documento, não por ramo.


## bertscore_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.9206 | 0.9197 | 0.0234 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.9224 | 0.9225 | 0.0236 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.9315 | 0.9337 | 0.0254 |
| Corpus humano | corpus | natural | 154 | 0.9400 | 0.9399 | 0.0219 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9192 | 0.9193 | 0.0144 |

## bertscore_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.9290 | 0.9281 | 0.0222 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.9303 | 0.9313 | 0.0226 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.9380 | 0.9393 | 0.0237 |
| Corpus humano | corpus | natural | 154 | 0.9478 | 0.9497 | 0.0194 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9308 | 0.9319 | 0.0162 |

## bertscore_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.9125 | 0.9104 | 0.0259 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.9147 | 0.9117 | 0.0258 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.9252 | 0.9276 | 0.0281 |
| Corpus humano | corpus | natural | 154 | 0.9325 | 0.9327 | 0.0255 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9080 | 0.9073 | 0.0155 |

## brunet

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 10.9333 | 11.0150 | 0.5000 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 10.9305 | 10.9006 | 0.4911 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 11.0159 | 11.0716 | 0.5244 |
| Corpus humano | corpus | natural | 154 | 11.2930 | 11.2873 | 0.5549 |
| Corpus humano | corpus | original | 154 | 11.3238 | 11.3517 | 0.4865 |
| Corpus humano | corpus | strong | 154 | 11.1609 | 11.2342 | 0.5802 |

## cross_entropy

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.6274 | 0.6193 | 0.0567 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.6235 | 0.6217 | 0.0558 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.6231 | 0.6207 | 0.0555 |
| Corpus humano | corpus | natural | 154 | 0.6213 | 0.6190 | 0.0628 |
| Corpus humano | corpus | original | 154 | 0.6053 | 0.6053 | 0.0616 |
| Corpus humano | corpus | strong | 154 | 0.6363 | 0.6391 | 0.0579 |

## dalechall_adapted

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 10.2275 | 10.2173 | 0.8196 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 10.3951 | 10.3559 | 0.7866 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 10.4534 | 10.4453 | 0.7834 |
| Corpus humano | corpus | natural | 154 | 9.9532 | 9.8717 | 0.7213 |
| Corpus humano | corpus | original | 154 | 10.7509 | 10.6887 | 0.7755 |
| Corpus humano | corpus | strong | 154 | 9.7439 | 9.6299 | 0.7373 |

## elapsed_time

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 154 | 227.3575 | 144.9126 | 225.9160 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## elapsed_without_backoff

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 154 | 226.1919 | 142.8284 | 224.0699 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## flesch

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 45.1978 | 45.6586 | 10.2945 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 43.5700 | 42.6495 | 10.4423 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 43.1431 | 42.6187 | 10.4734 |
| Corpus humano | corpus | natural | 154 | 48.9827 | 49.1062 | 9.6764 |
| Corpus humano | corpus | original | 154 | 40.9666 | 40.9006 | 10.1891 |
| Corpus humano | corpus | strong | 154 | 51.9104 | 52.5898 | 9.0546 |

## gunning_fox

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 20.8964 | 20.8567 | 2.0527 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 21.2316 | 21.3037 | 2.1495 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 21.3298 | 21.3860 | 2.0596 |
| Corpus humano | corpus | natural | 154 | 20.7765 | 20.4243 | 2.4408 |
| Corpus humano | corpus | original | 154 | 22.6612 | 22.2046 | 2.3758 |
| Corpus humano | corpus | strong | 154 | 19.7750 | 19.5957 | 2.0104 |

## hard_conjunctions_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.0141 | 0.0138 | 0.0078 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.0135 | 0.0134 | 0.0080 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.0138 | 0.0133 | 0.0077 |
| Corpus humano | corpus | natural | 154 | 0.0139 | 0.0138 | 0.0080 |
| Corpus humano | corpus | original | 154 | 0.0162 | 0.0161 | 0.0078 |
| Corpus humano | corpus | strong | 154 | 0.0116 | 0.0112 | 0.0074 |

## input_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 105 | 24539.3333 | 23230.0000 | 9598.1630 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## llm_calls

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 154 | 10.7727 | 11.0000 | 2.8664 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.4782 | 0.4891 | 0.1777 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.5006 | 0.5000 | 0.1798 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.5115 | 0.5000 | 0.1565 |
| Corpus humano | corpus | natural | 154 | 0.5425 | 0.5442 | 0.2016 |
| Corpus humano | corpus | original | 154 | 0.6571 | 0.6583 | 0.1586 |
| Corpus humano | corpus | strong | 154 | 0.4258 | 0.3970 | 0.1776 |

## lsa_adj_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.7511 | 0.7495 | 0.0465 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.7525 | 0.7505 | 0.0450 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.7568 | 0.7609 | 0.0431 |
| Corpus humano | corpus | natural | 154 | 0.7655 | 0.7639 | 0.0516 |
| Corpus humano | corpus | original | 154 | 0.7872 | 0.7874 | 0.0441 |
| Corpus humano | corpus | strong | 154 | 0.7438 | 0.7421 | 0.0470 |

## lsa_adj_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.0884 | 0.0878 | 0.0261 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.0901 | 0.0915 | 0.0273 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.0882 | 0.0866 | 0.0271 |
| Corpus humano | corpus | natural | 154 | 0.0949 | 0.0891 | 0.0339 |
| Corpus humano | corpus | original | 154 | 0.0862 | 0.0809 | 0.0345 |
| Corpus humano | corpus | strong | 154 | 0.0986 | 0.0919 | 0.0314 |

## lsa_givenness_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.8287 | 0.8299 | 0.0338 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.8291 | 0.8283 | 0.0314 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.8327 | 0.8330 | 0.0312 |
| Corpus humano | corpus | natural | 154 | 0.8422 | 0.8416 | 0.0356 |
| Corpus humano | corpus | original | 154 | 0.8562 | 0.8547 | 0.0303 |
| Corpus humano | corpus | strong | 154 | 0.8264 | 0.8263 | 0.0335 |

## lsa_givenness_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.0757 | 0.0738 | 0.0243 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.0761 | 0.0742 | 0.0248 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.0761 | 0.0754 | 0.0248 |
| Corpus humano | corpus | natural | 154 | 0.0780 | 0.0729 | 0.0275 |
| Corpus humano | corpus | original | 154 | 0.0711 | 0.0668 | 0.0305 |
| Corpus humano | corpus | strong | 154 | 0.0809 | 0.0783 | 0.0258 |

## medium_long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.1227 | 0.1111 | 0.0842 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.1080 | 0.1053 | 0.0765 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.1139 | 0.1062 | 0.0771 |
| Corpus humano | corpus | natural | 154 | 0.0972 | 0.0817 | 0.0864 |
| Corpus humano | corpus | original | 154 | 0.0801 | 0.0732 | 0.0725 |
| Corpus humano | corpus | strong | 154 | 0.1212 | 0.1053 | 0.0894 |

## output_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 105 | 29070.6952 | 28192.0000 | 10557.6390 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## retry_wait_seconds

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 154 | 1.1656 | 0.0000 | 8.2964 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.5275 | 0.5250 | 0.1063 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.5354 | 0.5325 | 0.1018 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.5701 | 0.5759 | 0.1066 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.5646 | 0.5681 | 0.1017 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.5705 | 0.5646 | 0.1013 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.5887 | 0.5980 | 0.1022 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.5075 | 0.5086 | 0.1306 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.5152 | 0.5073 | 0.1242 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.5650 | 0.5733 | 0.1350 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.4893 | 0.4830 | 0.0923 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.4992 | 0.4911 | 0.0894 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.5231 | 0.5220 | 0.0924 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.4863 | 0.4829 | 0.0774 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.4942 | 0.4855 | 0.0794 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.5027 | 0.5047 | 0.0765 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.5032 | 0.5095 | 0.1248 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.5136 | 0.5105 | 0.1194 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.5561 | 0.5570 | 0.1307 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_multi_reference

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 35.3524 | 35.5269 | 5.4498 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 35.3768 | 35.2296 | 5.0087 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 36.5803 | 36.7157 | 4.9828 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_natural

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 33.5185 | 33.5532 | 6.3392 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 33.4619 | 33.5451 | 5.9876 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 34.9824 | 34.8440 | 5.8929 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_strong

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 36.7164 | 36.9705 | 5.1001 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 36.8526 | 36.7097 | 4.5477 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 37.7505 | 37.6975 | 4.5992 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## simple_word_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 0.7004 | 0.6980 | 0.0598 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 0.6895 | 0.6923 | 0.0604 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 0.6887 | 0.6962 | 0.0580 |
| Corpus humano | corpus | natural | 154 | 0.7575 | 0.7600 | 0.0579 |
| Corpus humano | corpus | original | 154 | 0.6921 | 0.6931 | 0.0544 |
| Corpus humano | corpus | strong | 154 | 0.7638 | 0.7697 | 0.0623 |

## text_length

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | aggressive | 154 | 1642.3961 | 1660.0000 | 531.8492 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | moderate | 154 | 1660.2987 | 1593.5000 | 516.2903 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | simple | 154 | 1771.4351 | 1700.5000 | 593.4197 |
| Corpus humano | corpus | natural | 154 | 1873.2922 | 1711.5000 | 708.1285 |
| Corpus humano | corpus | original | 154 | 2212.6429 | 2121.0000 | 758.2369 |
| Corpus humano | corpus | strong | 154 | 1624.8117 | 1603.5000 | 571.6988 |
