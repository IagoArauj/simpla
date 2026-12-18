# Comparação das execuções — médias

Médias aritméticas das observações finitas disponíveis, por run e versão. `n` pode variar: as médias entre modelos não necessariamente usam os mesmos documentos. Ausências não são zero. Veja `values.csv` para análises de coortes pareadas.

O nome é o modelo do simplificador; o manifesto preserva os modelos de todos os papéis. A versão `execution` contém recursos por documento, não por ramo.


## bertscore_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.9306 | 0.9292 | 0.0281 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.9329 | 0.9327 | 0.0313 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.9400 | 0.9390 | 0.0305 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.9187 | 0.9162 | 0.0228 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.9212 | 0.9215 | 0.0238 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.9335 | 0.9359 | 0.0253 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.9152 | 0.9155 | 0.0211 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.9235 | 0.9250 | 0.0222 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.9295 | 0.9309 | 0.0250 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.9175 | 0.9120 | 0.0304 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.9318 | 0.9332 | 0.0355 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.9371 | 0.9403 | 0.0378 |
| Corpus humano | corpus | natural | 154 | 0.9400 | 0.9399 | 0.0219 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9192 | 0.9193 | 0.0144 |

## bertscore_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.9380 | 0.9393 | 0.0254 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.9397 | 0.9403 | 0.0286 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.9464 | 0.9442 | 0.0281 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.9279 | 0.9268 | 0.0217 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.9296 | 0.9282 | 0.0225 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.9405 | 0.9431 | 0.0233 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.9218 | 0.9210 | 0.0199 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.9287 | 0.9300 | 0.0213 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.9347 | 0.9379 | 0.0234 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.9293 | 0.9264 | 0.0256 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.9421 | 0.9433 | 0.0288 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.9465 | 0.9479 | 0.0318 |
| Corpus humano | corpus | natural | 154 | 0.9478 | 0.9497 | 0.0194 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9308 | 0.9319 | 0.0162 |

## bertscore_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.9235 | 0.9230 | 0.0320 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.9262 | 0.9250 | 0.0347 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.9337 | 0.9333 | 0.0340 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.9098 | 0.9060 | 0.0250 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.9130 | 0.9084 | 0.0262 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.9267 | 0.9283 | 0.0283 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.9088 | 0.9089 | 0.0230 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.9184 | 0.9186 | 0.0240 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.9245 | 0.9237 | 0.0273 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.9062 | 0.9013 | 0.0363 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.9221 | 0.9254 | 0.0435 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.9282 | 0.9315 | 0.0448 |
| Corpus humano | corpus | natural | 154 | 0.9325 | 0.9327 | 0.0255 |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 154 | 0.9080 | 0.9073 | 0.0155 |

## brunet

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 11.2320 | 11.1128 | 1.8232 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 11.0634 | 11.0691 | 0.5205 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 11.1943 | 11.1692 | 1.0620 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 10.8880 | 10.9036 | 0.4842 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 10.8630 | 10.8891 | 0.5217 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 10.9981 | 11.0484 | 0.5271 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 11.1135 | 11.0906 | 0.4527 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 11.0487 | 11.0408 | 0.4589 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 10.9918 | 11.0174 | 0.4889 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 11.0633 | 11.0978 | 0.6022 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 10.9828 | 11.0753 | 0.6951 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 11.0584 | 11.1357 | 0.6100 |
| Corpus humano | corpus | natural | 154 | 11.2930 | 11.2873 | 0.5549 |
| Corpus humano | corpus | original | 154 | 11.3238 | 11.3517 | 0.4865 |
| Corpus humano | corpus | strong | 154 | 11.1609 | 11.2342 | 0.5802 |

## cross_entropy

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.6231 | 0.6200 | 0.0680 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.6165 | 0.6097 | 0.0594 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.6177 | 0.6116 | 0.0612 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.6353 | 0.6279 | 0.0571 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.6320 | 0.6316 | 0.0577 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.6258 | 0.6257 | 0.0539 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.6315 | 0.6270 | 0.0595 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.6209 | 0.6204 | 0.0655 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.6106 | 0.6016 | 0.0600 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.5777 | 0.5786 | 0.0576 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.5801 | 0.5817 | 0.0589 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.5853 | 0.5839 | 0.0643 |
| Corpus humano | corpus | natural | 154 | 0.6213 | 0.6190 | 0.0628 |
| Corpus humano | corpus | original | 154 | 0.6053 | 0.6053 | 0.0616 |
| Corpus humano | corpus | strong | 154 | 0.6363 | 0.6391 | 0.0579 |

## dalechall_adapted

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 10.4928 | 10.4513 | 0.8403 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 10.5839 | 10.5552 | 0.8454 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 10.6074 | 10.5781 | 0.8126 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 10.1085 | 10.0810 | 0.8196 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 10.3648 | 10.3438 | 0.7631 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 10.3901 | 10.3591 | 0.8108 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 10.0249 | 9.9390 | 0.7744 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 10.4907 | 10.4592 | 0.7887 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 10.7086 | 10.7195 | 0.8185 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 10.2578 | 10.2619 | 0.8787 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 10.6024 | 10.5168 | 0.8382 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 10.5606 | 10.4677 | 0.8325 |
| Corpus humano | corpus | natural | 154 | 9.9532 | 9.8717 | 0.7213 |
| Corpus humano | corpus | original | 154 | 10.7509 | 10.6887 | 0.7755 |
| Corpus humano | corpus | strong | 154 | 9.7439 | 9.6299 | 0.7373 |

## elapsed_time

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 154 | 30.6611 | 28.6307 | 15.3611 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 154 | 68.1846 | 65.1050 | 44.1759 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 154 | 364.2348 | 291.0729 | 264.9789 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 154 | 91.1188 | 77.9109 | 54.6544 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## flesch

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 44.5274 | 44.6101 | 11.8096 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 43.0894 | 42.9516 | 10.9199 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 42.9178 | 43.3560 | 11.3980 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 47.5506 | 48.3712 | 10.1572 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 44.4493 | 43.8370 | 10.3419 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 43.7748 | 43.4856 | 10.9495 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 48.3727 | 47.5057 | 9.8096 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 41.5404 | 41.7332 | 10.9583 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 38.2911 | 38.5117 | 11.2243 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 42.4056 | 43.7685 | 11.1270 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 39.7414 | 39.1862 | 10.7958 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 40.7657 | 40.8761 | 11.0843 |
| Corpus humano | corpus | natural | 154 | 48.9827 | 49.1062 | 9.6764 |
| Corpus humano | corpus | original | 154 | 40.9666 | 40.9006 | 10.1891 |
| Corpus humano | corpus | strong | 154 | 51.9104 | 52.5898 | 9.0546 |

## gunning_fox

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 21.1954 | 21.0567 | 2.7280 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 21.7871 | 21.4485 | 2.5861 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 21.7220 | 21.9043 | 2.4461 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 20.2937 | 20.1956 | 2.2566 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 20.9936 | 20.9825 | 2.1110 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 21.2521 | 21.2493 | 2.2600 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 20.2768 | 20.5158 | 2.1683 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 21.8620 | 21.9123 | 2.3480 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 22.5805 | 22.5498 | 2.3311 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 22.0628 | 21.8140 | 2.4871 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 22.8694 | 22.6646 | 2.4565 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 22.7312 | 22.5189 | 2.2660 |
| Corpus humano | corpus | natural | 154 | 20.7765 | 20.4243 | 2.4408 |
| Corpus humano | corpus | original | 154 | 22.6612 | 22.2046 | 2.3758 |
| Corpus humano | corpus | strong | 154 | 19.7750 | 19.5957 | 2.0104 |

## hard_conjunctions_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.0141 | 0.0141 | 0.0085 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.0153 | 0.0149 | 0.0084 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.0139 | 0.0141 | 0.0084 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.0132 | 0.0125 | 0.0080 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.0121 | 0.0124 | 0.0070 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.0131 | 0.0126 | 0.0071 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.0156 | 0.0151 | 0.0083 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.0146 | 0.0149 | 0.0082 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.0145 | 0.0143 | 0.0072 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.0195 | 0.0176 | 0.0109 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.0191 | 0.0174 | 0.0112 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.0173 | 0.0161 | 0.0094 |
| Corpus humano | corpus | natural | 154 | 0.0139 | 0.0138 | 0.0080 |
| Corpus humano | corpus | original | 154 | 0.0162 | 0.0161 | 0.0078 |
| Corpus humano | corpus | strong | 154 | 0.0116 | 0.0112 | 0.0074 |

## input_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 145 | 45157.8138 | 45604.0000 | 11943.9007 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 18 | 14463.3889 | 13161.5000 | 4355.8585 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 111 | 28194.9189 | 26860.0000 | 8749.5405 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 150 | 24017.7733 | 24148.5000 | 8879.5555 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## llm_calls

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 154 | 14.6234 | 15.0000 | 4.6738 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 154 | 6.7143 | 7.0000 | 3.7586 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 154 | 9.7143 | 10.0000 | 3.0330 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 154 | 11.3247 | 11.0000 | 3.4183 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.5051 | 0.5000 | 0.2024 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.5560 | 0.5484 | 0.1984 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.5535 | 0.5714 | 0.2037 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.4508 | 0.4444 | 0.1934 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.4808 | 0.4737 | 0.1755 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.5152 | 0.5000 | 0.1539 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4711 | 0.4706 | 0.1747 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5414 | 0.5385 | 0.1943 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5691 | 0.5714 | 0.1840 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.6894 | 0.6899 | 0.1793 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.7005 | 0.7000 | 0.1778 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.6965 | 0.6923 | 0.1509 |
| Corpus humano | corpus | natural | 154 | 0.5425 | 0.5442 | 0.2016 |
| Corpus humano | corpus | original | 154 | 0.6571 | 0.6583 | 0.1586 |
| Corpus humano | corpus | strong | 154 | 0.4258 | 0.3970 | 0.1776 |

## lsa_adj_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.7513 | 0.7556 | 0.0528 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.7597 | 0.7617 | 0.0557 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.7605 | 0.7584 | 0.0468 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.7463 | 0.7482 | 0.0493 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.7457 | 0.7440 | 0.0480 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.7526 | 0.7498 | 0.0448 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.7521 | 0.7641 | 0.0661 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.7590 | 0.7589 | 0.0539 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.7611 | 0.7665 | 0.0510 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.7973 | 0.8042 | 0.0460 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.8003 | 0.8043 | 0.0456 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.7956 | 0.7994 | 0.0441 |
| Corpus humano | corpus | natural | 154 | 0.7655 | 0.7639 | 0.0516 |
| Corpus humano | corpus | original | 154 | 0.7872 | 0.7874 | 0.0441 |
| Corpus humano | corpus | strong | 154 | 0.7438 | 0.7421 | 0.0470 |

## lsa_adj_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.0958 | 0.0893 | 0.0413 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.0873 | 0.0813 | 0.0398 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.0865 | 0.0827 | 0.0298 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.0913 | 0.0884 | 0.0308 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.0920 | 0.0878 | 0.0300 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.0891 | 0.0837 | 0.0307 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.0941 | 0.0834 | 0.0514 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.0895 | 0.0840 | 0.0416 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.0877 | 0.0806 | 0.0414 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.0733 | 0.0698 | 0.0281 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.0695 | 0.0657 | 0.0319 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.0769 | 0.0714 | 0.0359 |
| Corpus humano | corpus | natural | 154 | 0.0949 | 0.0891 | 0.0339 |
| Corpus humano | corpus | original | 154 | 0.0862 | 0.0809 | 0.0345 |
| Corpus humano | corpus | strong | 154 | 0.0986 | 0.0919 | 0.0314 |

## lsa_givenness_mean

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.8269 | 0.8288 | 0.0385 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.8342 | 0.8331 | 0.0380 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.8344 | 0.8333 | 0.0341 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.8265 | 0.8255 | 0.0341 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.8249 | 0.8288 | 0.0344 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.8312 | 0.8301 | 0.0311 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.8315 | 0.8374 | 0.0428 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.8352 | 0.8372 | 0.0364 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.8369 | 0.8419 | 0.0342 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.8590 | 0.8632 | 0.0317 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.8595 | 0.8599 | 0.0305 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.8573 | 0.8611 | 0.0311 |
| Corpus humano | corpus | natural | 154 | 0.8422 | 0.8416 | 0.0356 |
| Corpus humano | corpus | original | 154 | 0.8562 | 0.8547 | 0.0303 |
| Corpus humano | corpus | strong | 154 | 0.8264 | 0.8263 | 0.0335 |

## lsa_givenness_std

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.0817 | 0.0731 | 0.0389 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.0753 | 0.0684 | 0.0353 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.0743 | 0.0716 | 0.0259 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.0749 | 0.0735 | 0.0258 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.0756 | 0.0716 | 0.0256 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.0742 | 0.0691 | 0.0268 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.0781 | 0.0704 | 0.0458 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.0714 | 0.0668 | 0.0339 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.0719 | 0.0632 | 0.0366 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.0628 | 0.0590 | 0.0220 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.0588 | 0.0545 | 0.0273 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.0646 | 0.0596 | 0.0339 |
| Corpus humano | corpus | natural | 154 | 0.0780 | 0.0729 | 0.0275 |
| Corpus humano | corpus | original | 154 | 0.0711 | 0.0668 | 0.0305 |
| Corpus humano | corpus | strong | 154 | 0.0809 | 0.0783 | 0.0258 |

## medium_long_sentence_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.1134 | 0.1111 | 0.0750 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.1002 | 0.0909 | 0.0723 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.1003 | 0.0909 | 0.0764 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.1168 | 0.1062 | 0.0764 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.1230 | 0.1154 | 0.0839 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.1170 | 0.1026 | 0.0893 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.1142 | 0.1111 | 0.0754 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.1115 | 0.1035 | 0.0828 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.1050 | 0.0955 | 0.0874 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.0949 | 0.0858 | 0.0916 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.0884 | 0.0801 | 0.0870 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.0901 | 0.0785 | 0.0820 |
| Corpus humano | corpus | natural | 154 | 0.0972 | 0.0817 | 0.0864 |
| Corpus humano | corpus | original | 154 | 0.0801 | 0.0732 | 0.0725 |
| Corpus humano | corpus | strong | 154 | 0.1212 | 0.1053 | 0.0894 |

## output_tokens

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 145 | 8142.6207 | 8291.0000 | 2726.7253 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 18 | 16972.1111 | 17114.0000 | 3390.3472 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 111 | 14932.7748 | 13683.0000 | 6999.1625 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 150 | 3404.4133 | 3258.0000 | 1590.3766 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 0 | — | — | — |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.5614 | 0.5595 | 0.1289 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.5703 | 0.5761 | 0.1364 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.5999 | 0.6054 | 0.1254 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.5228 | 0.5325 | 0.1007 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.5334 | 0.5434 | 0.1087 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.5773 | 0.5801 | 0.1078 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4868 | 0.4821 | 0.0956 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5225 | 0.5240 | 0.0911 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5441 | 0.5523 | 0.0991 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.5090 | 0.5050 | 0.1370 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.5579 | 0.5603 | 0.1599 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.5907 | 0.6120 | 0.1576 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.5844 | 0.5801 | 0.1246 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.5909 | 0.5812 | 0.1210 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.6106 | 0.6201 | 0.1232 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.5651 | 0.5731 | 0.0933 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.5737 | 0.5763 | 0.1027 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.5964 | 0.5931 | 0.0956 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.5028 | 0.5037 | 0.0974 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5341 | 0.5327 | 0.0924 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5584 | 0.5479 | 0.0965 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.5691 | 0.5676 | 0.1237 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.6078 | 0.6005 | 0.1229 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.6333 | 0.6388 | 0.1267 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_natural_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.5602 | 0.5645 | 0.1499 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.5647 | 0.5747 | 0.1679 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.6041 | 0.6048 | 0.1511 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.4969 | 0.4971 | 0.1268 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.5103 | 0.5000 | 0.1336 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.5737 | 0.5958 | 0.1402 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4834 | 0.4821 | 0.1150 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5228 | 0.5236 | 0.1164 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5435 | 0.5447 | 0.1277 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.4828 | 0.4738 | 0.1705 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.5482 | 0.5694 | 0.2039 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.5827 | 0.5911 | 0.1998 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_f1

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.5150 | 0.5215 | 0.1125 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.5211 | 0.5210 | 0.1168 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.5495 | 0.5613 | 0.1097 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.4886 | 0.4938 | 0.0871 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.5021 | 0.4969 | 0.0956 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.5382 | 0.5472 | 0.0931 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4536 | 0.4468 | 0.0869 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.4855 | 0.4921 | 0.0891 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5030 | 0.5070 | 0.0946 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.4747 | 0.4773 | 0.1160 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.5115 | 0.5209 | 0.1334 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.5417 | 0.5620 | 0.1285 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_precision

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.4971 | 0.4984 | 0.0952 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.5018 | 0.5036 | 0.0912 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.5198 | 0.5233 | 0.0941 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.4932 | 0.4913 | 0.0701 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.5042 | 0.4947 | 0.0784 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.5201 | 0.5189 | 0.0693 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4359 | 0.4313 | 0.0799 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.4621 | 0.4673 | 0.0819 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.4804 | 0.4808 | 0.0832 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.4915 | 0.4872 | 0.0917 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.5180 | 0.5160 | 0.0835 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.5397 | 0.5395 | 0.0835 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## rouge_l_strong_recall

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.5515 | 0.5629 | 0.1427 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.5542 | 0.5758 | 0.1596 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.5944 | 0.6014 | 0.1437 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.4936 | 0.4978 | 0.1233 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.5097 | 0.5024 | 0.1281 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.5692 | 0.5907 | 0.1339 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.4818 | 0.4813 | 0.1118 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.5195 | 0.5217 | 0.1160 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.5366 | 0.5385 | 0.1242 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.4811 | 0.4750 | 0.1628 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.5378 | 0.5553 | 0.1934 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.5713 | 0.5918 | 0.1865 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_multi_reference

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 36.4787 | 36.3325 | 4.8890 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 36.1156 | 36.3270 | 5.0904 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 36.9160 | 36.7627 | 4.8144 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 34.6962 | 34.0418 | 5.5675 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 35.1046 | 34.8012 | 5.3449 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 36.5008 | 36.2367 | 5.5437 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 34.1879 | 33.7090 | 5.1376 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 34.8819 | 34.8616 | 4.9396 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 35.0702 | 35.2121 | 5.1812 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 35.0812 | 34.3711 | 6.2683 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 36.2129 | 36.2408 | 7.7726 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 37.3002 | 37.7269 | 7.8161 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_natural

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 34.7911 | 34.4638 | 5.8500 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 34.4529 | 34.8134 | 5.8788 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 35.2962 | 34.9742 | 5.6327 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 32.9419 | 32.1065 | 6.3894 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 33.2630 | 33.1214 | 6.1352 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 34.9235 | 34.9913 | 6.5405 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 32.2599 | 31.4432 | 5.9666 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 32.9751 | 32.9510 | 5.8152 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 33.2400 | 33.4981 | 6.0784 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 33.2083 | 33.0290 | 7.1138 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 34.9327 | 35.3607 | 8.6852 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 36.0778 | 36.3002 | 8.7459 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## sari_strong

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 37.6414 | 37.8440 | 4.4876 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 37.3183 | 37.3456 | 4.8212 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 38.1136 | 37.8657 | 4.6585 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 36.0466 | 35.2358 | 5.1638 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 36.5613 | 36.6399 | 5.0179 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 37.6970 | 37.5794 | 5.0898 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 35.5616 | 35.4836 | 4.6580 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 36.2783 | 35.7600 | 4.4872 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 36.4744 | 36.4621 | 4.6835 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 36.4810 | 35.5443 | 6.0248 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 37.1178 | 37.0649 | 7.2184 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 38.1921 | 38.3343 | 7.3066 |
| Corpus humano | corpus | natural | 0 | — | — | — |
| Corpus humano | corpus | original | 0 | — | — | — |
| Corpus humano | corpus | strong | 0 | — | — | — |

## simple_word_ratio

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 0.6886 | 0.6903 | 0.0592 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 0.6833 | 0.6882 | 0.0631 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 0.6843 | 0.6909 | 0.0582 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 0.7078 | 0.7095 | 0.0579 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 0.6941 | 0.6941 | 0.0575 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 0.6970 | 0.6920 | 0.0538 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 0.7117 | 0.7168 | 0.0600 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 0.6837 | 0.6847 | 0.0591 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 0.6700 | 0.6721 | 0.0600 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 0.7198 | 0.7234 | 0.0665 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 0.6974 | 0.6963 | 0.0627 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 0.7004 | 0.6964 | 0.0631 |
| Corpus humano | corpus | natural | 154 | 0.7575 | 0.7600 | 0.0579 |
| Corpus humano | corpus | original | 154 | 0.6921 | 0.6931 | 0.0544 |
| Corpus humano | corpus | strong | 154 | 0.7638 | 0.7697 | 0.0623 |

## text_length

| Modelo / referência | Run ID | Versão | n | Média | Mediana | Desvio-padrão |
|---|---|---|---:|---:|---:|---:|
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | aggressive | 145 | 1837.3172 | 1687.0000 | 1272.3249 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | execution | 0 | — | — | — |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | moderate | 145 | 1712.3655 | 1640.0000 | 576.0101 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | simple | 145 | 1898.6000 | 1752.0000 | 1308.3802 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | aggressive | 116 | 1560.9397 | 1549.0000 | 447.1134 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | execution | 0 | — | — | — |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | moderate | 117 | 1600.9573 | 1581.0000 | 500.4687 |
| liquid/lfm-2.5-2.6b:free | 6eea9265-437d-4e9c-bc16-dcd0a94cbcb8 | simple | 116 | 1728.1983 | 1677.5000 | 570.0687 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | aggressive | 147 | 1690.6531 | 1656.0000 | 459.0347 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | execution | 0 | — | — | — |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | moderate | 147 | 1765.8231 | 1731.0000 | 531.5523 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | simple | 146 | 1767.2808 | 1761.5000 | 543.0486 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | aggressive | 154 | 1533.1948 | 1482.5000 | 560.8998 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | execution | 0 | — | — | — |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | moderate | 154 | 1604.7857 | 1575.5000 | 600.2858 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | simple | 154 | 1640.3052 | 1560.5000 | 591.6161 |
| Corpus humano | corpus | natural | 154 | 1873.2922 | 1711.5000 | 708.1285 |
| Corpus humano | corpus | original | 154 | 2212.6429 | 2121.0000 | 758.2369 |
| Corpus humano | corpus | strong | 154 | 1624.8117 | 1603.5000 | 571.6988 |
