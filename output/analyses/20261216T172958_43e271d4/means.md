# Comparação das execuções — médias

Médias aritméticas das observações finitas disponíveis, por run e versão. `n` pode variar: as médias entre modelos não necessariamente usam os mesmos documentos. Ausências não são zero. Veja `values.csv` para análises de coortes pareadas.

O nome é o modelo do simplificador; o manifesto preserva os modelos de todos os papéis. A versão `execution` contém recursos por documento, não por ramo.


## bertscore_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.9238 | 0.9226 | 0.0315 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.9262 | 0.9258 | 0.0284 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.9259 | 0.9259 | 0.0318 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9400 | 0.9399 | 0.0219 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9192 | 0.9193 | 0.0144 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.9235 | 0.9238 | 0.0329 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## bertscore_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.9319 | 0.9304 | 0.0279 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.9343 | 0.9343 | 0.0263 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.9341 | 0.9339 | 0.0281 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9478 | 0.9497 | 0.0194 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9308 | 0.9319 | 0.0162 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.9318 | 0.9327 | 0.0290 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## bertscore_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.9159 | 0.9128 | 0.0358 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.9183 | 0.9164 | 0.0314 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.9180 | 0.9170 | 0.0361 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.9325 | 0.9327 | 0.0255 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9080 | 0.9073 | 0.0155 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.9154 | 0.9148 | 0.0378 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## brunet

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 11.2930 | 11.2873 | 0.5549 |
| Corpus humano | corpus | original | 154 | 11.3238 | 11.3517 | 0.4865 |
| Corpus humano | corpus | strong | 154 | 11.1609 | 11.2342 | 0.5802 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## cross_entropy

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.6213 | 0.6190 | 0.0628 |
| Corpus humano | corpus | original | 154 | 0.6053 | 0.6053 | 0.0616 |
| Corpus humano | corpus | strong | 154 | 0.6363 | 0.6391 | 0.0579 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## dalechall_adapted

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 10.2461 | 10.1804 | 0.8287 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 10.2925 | 10.2326 | 0.8028 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 10.2521 | 10.2225 | 0.8556 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 9.9532 | 9.8717 | 0.7213 |
| Corpus humano | corpus | original | 154 | 10.7509 | 10.6887 | 0.7755 |
| Corpus humano | corpus | strong | 154 | 9.7439 | 9.6299 | 0.7373 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 10.3757 | 10.2774 | 0.8721 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## elapsed_time

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 154 | 6.3404 | 6.1966 | 1.7674 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 154 | 7.6465 | 7.1191 | 2.9477 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 154 | 2.0912 | 1.9904 | 1.0093 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 154 | 10.8164 | 11.6700 | 8.3943 |

## elapsed_without_backoff

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 154 | 6.3404 | 6.1966 | 1.7674 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 154 | 7.6465 | 7.1191 | 2.9477 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 154 | 2.0912 | 1.9904 | 1.0093 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 154 | 10.8164 | 11.6700 | 8.3943 |

## flesch

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 47.3199 | 47.3336 | 11.4383 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 47.3726 | 47.2675 | 10.6662 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 47.4546 | 47.4943 | 11.3123 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 48.9827 | 49.1062 | 9.6764 |
| Corpus humano | corpus | original | 154 | 40.9666 | 40.9006 | 10.1891 |
| Corpus humano | corpus | strong | 154 | 51.9104 | 52.5898 | 9.0546 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 45.2844 | 45.7646 | 11.0448 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## gunning_fox

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 20.8528 | 20.6169 | 2.6236 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 20.5190 | 20.5016 | 2.3659 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 20.7801 | 20.9508 | 2.5984 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 20.7765 | 20.4243 | 2.4408 |
| Corpus humano | corpus | original | 154 | 22.6612 | 22.2046 | 2.3758 |
| Corpus humano | corpus | strong | 154 | 19.7750 | 19.5957 | 2.0104 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 21.3434 | 21.2196 | 2.6106 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## hard_conjunctions_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0139 | 0.0138 | 0.0080 |
| Corpus humano | corpus | original | 154 | 0.0162 | 0.0161 | 0.0078 |
| Corpus humano | corpus | strong | 154 | 0.0116 | 0.0112 | 0.0074 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## input_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 154 | 4723.9805 | 4633.5000 | 817.5637 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 149 | 4012.6309 | 4032.0000 | 525.7885 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 154 | 1229.7597 | 1209.5000 | 190.0582 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 154 | 8505.3312 | 9442.5000 | 4578.0223 |

## llm_calls

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 154 | 3.0000 | 3.0000 | 0.0000 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 154 | 1.9675 | 2.0000 | 0.1778 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 154 | 1.0000 | 1.0000 | 0.0000 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 154 | 4.2727 | 6.0000 | 1.8866 |

## long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.5371 | 0.5454 | 0.2098 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.4625 | 0.4706 | 0.2027 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.5421 | 0.5454 | 0.2027 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.5425 | 0.5442 | 0.2016 |
| Corpus humano | corpus | original | 154 | 0.6571 | 0.6583 | 0.1586 |
| Corpus humano | corpus | strong | 154 | 0.4258 | 0.3970 | 0.1776 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.5766 | 0.5695 | 0.2110 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## lsa_adj_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.7655 | 0.7639 | 0.0516 |
| Corpus humano | corpus | original | 154 | 0.7872 | 0.7874 | 0.0441 |
| Corpus humano | corpus | strong | 154 | 0.7438 | 0.7421 | 0.0470 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## lsa_adj_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0949 | 0.0891 | 0.0339 |
| Corpus humano | corpus | original | 154 | 0.0862 | 0.0809 | 0.0345 |
| Corpus humano | corpus | strong | 154 | 0.0986 | 0.0919 | 0.0314 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## lsa_givenness_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.8422 | 0.8416 | 0.0356 |
| Corpus humano | corpus | original | 154 | 0.8562 | 0.8547 | 0.0303 |
| Corpus humano | corpus | strong | 154 | 0.8264 | 0.8263 | 0.0335 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## lsa_givenness_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0780 | 0.0729 | 0.0275 |
| Corpus humano | corpus | original | 154 | 0.0711 | 0.0668 | 0.0305 |
| Corpus humano | corpus | strong | 154 | 0.0809 | 0.0783 | 0.0258 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## medium_long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.0972 | 0.0817 | 0.0864 |
| Corpus humano | corpus | original | 154 | 0.0801 | 0.0732 | 0.0725 |
| Corpus humano | corpus | strong | 154 | 0.1212 | 0.1053 | 0.0894 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## output_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 154 | 1285.0584 | 1219.0000 | 452.9918 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 149 | 1560.2752 | 1610.0000 | 336.1680 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 154 | 455.2403 | 420.5000 | 333.1039 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 154 | 1976.5714 | 2046.5000 | 1519.8371 |

## retry_wait_seconds

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 154 | 0.0000 | 0.0000 | 0.0000 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 154 | 0.0000 | 0.0000 | 0.0000 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 154 | 0.0000 | 0.0000 | 0.0000 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 154 | 0.0000 | 0.0000 | 0.0000 |

## rouge_l_natural_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.5323 | 0.5263 | 0.1364 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.5483 | 0.5491 | 0.1182 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.5416 | 0.5393 | 0.1402 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.5203 | 0.5266 | 0.1530 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## rouge_l_natural_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.5600 | 0.5566 | 0.1137 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.5788 | 0.5799 | 0.1133 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.5680 | 0.5630 | 0.1189 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.5525 | 0.5539 | 0.1222 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## rouge_l_natural_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.5237 | 0.5178 | 0.1730 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.5386 | 0.5220 | 0.1495 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.5359 | 0.5386 | 0.1721 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.5153 | 0.5209 | 0.1883 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## rouge_l_strong_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.4893 | 0.4843 | 0.1211 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.5076 | 0.5031 | 0.1030 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.4957 | 0.4927 | 0.1163 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.4806 | 0.4930 | 0.1333 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## rouge_l_strong_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.4788 | 0.4803 | 0.0924 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.4970 | 0.4959 | 0.0889 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.4840 | 0.4786 | 0.0877 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.4743 | 0.4815 | 0.0963 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## rouge_l_strong_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.5150 | 0.5048 | 0.1664 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.5334 | 0.5179 | 0.1419 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.5256 | 0.5234 | 0.1611 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.5081 | 0.5182 | 0.1778 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## sari_multi_reference

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 35.1311 | 34.7238 | 6.0166 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 36.0260 | 35.1490 | 5.8160 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 35.2577 | 35.2894 | 5.6909 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 34.6853 | 34.6420 | 6.3962 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## sari_natural

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 33.4159 | 33.1662 | 6.7110 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 34.1665 | 33.6532 | 6.7199 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 33.6690 | 33.5280 | 6.4895 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 33.0440 | 32.9421 | 7.2031 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## sari_strong

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 36.2870 | 35.8325 | 5.5312 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 37.3774 | 36.7963 | 5.3460 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 36.3393 | 36.4815 | 5.2801 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 35.8223 | 35.4182 | 5.9049 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## simple_word_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 0.7091 | 0.7135 | 0.0631 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 0.6972 | 0.6951 | 0.0621 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 0.7086 | 0.7104 | 0.0636 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 0.7575 | 0.7600 | 0.0579 |
| Corpus humano | corpus | original | 154 | 0.6921 | 0.6931 | 0.0544 |
| Corpus humano | corpus | strong | 154 | 0.7638 | 0.7697 | 0.0623 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 0.7020 | 0.7040 | 0.0640 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |

## text_length

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | aggressive | 154 | 1665.4156 | 1601.5000 | 584.6182 |
| nvidia/nemotron-3-nano-30b-a3b [796be74a-fbd6-4daf-9e4f-a0ec8185da19] | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | aggressive | 149 | 1682.9597 | 1676.0000 | 602.3551 |
| nvidia/nemotron-3-nano-30b-a3b [855bd403-9275-4898-9876-fe3a89a34e61] | 855bd403-9275-4898-9876-fe3a89a34e61 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | aggressive | 154 | 1768.1429 | 1623.0000 | 1315.1768 |
| nvidia/nemotron-3-nano-30b-a3b [893e6690-5a8f-49a1-a9eb-5b6c83309442] | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | execution | 0 | — | — | — |
| Corpus humano | corpus | natural | 154 | 1873.2922 | 1711.5000 | 708.1285 |
| Corpus humano | corpus | original | 154 | 2212.6429 | 2121.0000 | 758.2369 |
| Corpus humano | corpus | strong | 154 | 1624.8117 | 1603.5000 | 571.6988 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | aggressive | 154 | 1715.6688 | 1568.5000 | 1213.2395 |
| nvidia/nemotron-3-nano-30b-a3b [de32df6b-3a3b-41a8-934f-944318f85842] | de32df6b-3a3b-41a8-934f-944318f85842 | execution | 0 | — | — | — |
