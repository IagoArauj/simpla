# Relatório operacional offline

llm_calls conta invocações lógicas; retries técnicos não estão necessariamente contados.
Tempos em segundos. retry_wait_seconds mede backoff somente sem outra chamada ativa; elapsed_without_backoff exclui apenas esse backoff, não toda espera do provider.
total_tokens ausente pode ser derivado pela soma exata de input_tokens + output_tokens conhecidos (source=derived_input_output), não uma estimativa.
Estatísticas por documento observado nos results; não representam documentos ausentes da run.
Campos CSV vazios = desconhecidos. Somas conhecidas não são totais reais quando incompletas.
Categorias e estágios inferidos são heurísticos; mensagens brutas e IDs de documentos não são exibidos aqui.
Tentativas são eventos persistidos, não retries internos do provider. Falhas finais e impacto propagado não somam novos eventos quando já representados.
Comparações são descritivas, não causais e sem teste de significância. A comparação entre runs é não pareada: usa documentos observados em cada run, sem alinhamento de IDs ou amostras.

## openai/gpt-oss-120b

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | approval | 137 | 154 |
| completed | content\_policy | 2 | 154 |
| completed | revision\_limit | 9 | 154 |
| failed | invalid\_response | 1 | 154 |
| partial | invalid\_response | 5 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 9.318 | 154 | 154 | 0 | 1 | 1435 |
| input\_tokens | 2.385e+04 | 148 | 154 | 6 | 0.961 | 3.53e+06 |
| output\_tokens | 1.401e+04 | 148 | 154 | 6 | 0.961 | 2.074e+06 |
| total\_tokens | 3.787e+04 | 148 | 154 | 6 | 0.961 | 5.604e+06 |
| elapsed\_time | 178.5 | 154 | 154 | 0 | 1 | 2.749e+04 |
| retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 | 0 |
| elapsed\_without\_backoff | 178.5 | 154 | 154 | 0 | 1 | 2.749e+04 |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 150 | 4 | 0 | 0 | 0 |
| moderate | 154 | 154 | 0 | 153 | 1 | 0 | 0 | 0 |
| simple | 154 | 154 | 0 | 151 | 3 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 143 | 5 | 6 | 0 | 5 | 3 | 0.01948 | 1 | 0.006494 |
| moderate | 148 | 3 | 3 | 0 | 3 | 0 | 0 | 1 | 0.006494 |
| simple | 146 | 3 | 5 | 0 | 3 | 2 | 0.01299 | 1 | 0.006494 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 218 | 72 | 154 | 154 | 3 | 4 |
| moderate | 217 | 69 | 154 | 154 | 0 | 1 |
| simple | 206 | 58 | 154 | 154 | 2 | 3 |

### Motivos finais por branch

| Branch | approval | revision\_limit | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 143 | 5 | 0 | 0 | 4 | 0 | 2 | 0 | 154 | 154 | 1 |
| moderate | 148 | 3 | 0 | 0 | 1 | 0 | 2 | 0 | 154 | 154 | 1 |
| simple | 146 | 3 | 0 | 0 | 3 | 0 | 2 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |
| attempt | evaluator | invalid\_response | 4 |
| attempt | simplifier | invalid\_response | 1 |
| document | analyzer | invalid\_response | 1 |

### Conclusões descritivas

- Histórico de tentativas disponível: 462/462 branches observadas.
- Ranking erros próprios por contagem: aggressive: 3/154 observadas (1.9%).
- Maior taxa de erros próprios: aggressive: 3/154 (1.9%).
- Ranking impacto propagado por contagem: empate — aggressive: 1/154 observadas (0.6%); moderate: 1/154 observadas (0.6%); simple: 1/154 observadas (0.6%).
- Maior taxa de impacto propagado: empate — aggressive: 1/154 (0.6%); moderate: 1/154 (0.6%); simple: 1/154 (0.6%).
- Analyzer propagado (heurística): 1/154 documentos; impacto em 3 branches, não falhas independentes.
- Eventos operacionais: 6; tentativas com falha: 5; falhas finais de branch: 8 (não somar essas contagens).
- Limite de revisões: 11 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 148/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 148/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 148/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 154/154 documentos; média restrita aos valores conhecidos.

## qwen/qwen3-32b

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | approval | 89 | 154 |
| completed | revision\_limit | 22 | 154 |
| failed | invalid\_response | 7 | 154 |
| partial | invalid\_response | 36 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 9.714 | 154 | 154 | 0 | 1 | 1496 |
| input\_tokens | 2.819e+04 | 111 | 154 | 43 | 0.7208 | 3.13e+06 |
| output\_tokens | 1.493e+04 | 111 | 154 | 43 | 0.7208 | 1.658e+06 |
| total\_tokens | 4.313e+04 | 111 | 154 | 43 | 0.7208 | 4.787e+06 |
| elapsed\_time | 364.2 | 154 | 154 | 0 | 1 | 5.609e+04 |
| retry\_wait\_seconds | desconhecido | 0 | 154 | 154 | 0 | desconhecido |
| elapsed\_without\_backoff | desconhecido | 0 | 154 | 154 | 0 | desconhecido |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 127 | 27 | 0 | 0 | 0 |
| moderate | 154 | 154 | 0 | 135 | 19 | 0 | 0 | 0 |
| simple | 154 | 154 | 0 | 137 | 17 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 119 | 8 | 27 | 0 | 8 | 20 | 0.1299 | 7 | 0.04545 |
| moderate | 121 | 14 | 19 | 0 | 14 | 12 | 0.07792 | 7 | 0.04545 |
| simple | 129 | 8 | 17 | 0 | 8 | 10 | 0.06494 | 7 | 0.04545 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 226 | 87 | 154 | 154 | 20 | 27 |
| moderate | 246 | 113 | 154 | 154 | 12 | 19 |
| simple | 200 | 61 | 154 | 154 | 10 | 17 |

### Motivos finais por branch

| Branch | approval | revision\_limit | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 119 | 8 | 0 | 0 | 27 | 0 | 0 | 0 | 154 | 154 | 1 |
| moderate | 121 | 14 | 0 | 0 | 19 | 0 | 0 | 0 | 154 | 154 | 1 |
| simple | 129 | 8 | 0 | 0 | 17 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |
| attempt | evaluator | invalid\_response | 40 |
| attempt | simplifier | invalid\_response | 2 |
| document | analyzer | invalid\_response | 7 |

### Conclusões descritivas

- Histórico de tentativas disponível: 462/462 branches observadas.
- Ranking erros próprios por contagem: aggressive: 20/154 observadas (13.0%).
- Maior taxa de erros próprios: aggressive: 20/154 (13.0%).
- Ranking impacto propagado por contagem: empate — aggressive: 7/154 observadas (4.5%); moderate: 7/154 observadas (4.5%); simple: 7/154 observadas (4.5%).
- Maior taxa de impacto propagado: empate — aggressive: 7/154 (4.5%); moderate: 7/154 (4.5%); simple: 7/154 (4.5%).
- Analyzer propagado (heurística): 7/154 documentos; impacto em 21 branches, não falhas independentes.
- Eventos operacionais: 49; tentativas com falha: 42; falhas finais de branch: 63 (não somar essas contagens).
- Limite de revisões: 30 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 111/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 111/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 111/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 0/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 0/154 documentos; média restrita aos valores conhecidos.

## mistralai/mistral-nemo

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | approval | 90 | 154 |
| completed | revision\_limit | 60 | 154 |
| partial | invalid\_response | 4 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 11.32 | 154 | 154 | 0 | 1 | 1744 |
| input\_tokens | 2.402e+04 | 150 | 154 | 4 | 0.974 | 3.603e+06 |
| output\_tokens | 3404 | 150 | 154 | 4 | 0.974 | 5.107e+05 |
| total\_tokens | 2.742e+04 | 150 | 154 | 4 | 0.974 | 4.113e+06 |
| elapsed\_time | 91.12 | 154 | 154 | 0 | 1 | 1.403e+04 |
| retry\_wait\_seconds | desconhecido | 0 | 154 | 154 | 0 | desconhecido |
| elapsed\_without\_backoff | desconhecido | 0 | 154 | 154 | 0 | desconhecido |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 151 | 3 | 0 | 0 | 0 |
| moderate | 154 | 154 | 0 | 154 | 0 | 0 | 0 | 0 |
| simple | 154 | 154 | 0 | 153 | 1 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 97 | 54 | 3 | 0 | 54 | 3 | 0.01948 | 0 | 0 |
| moderate | 128 | 26 | 0 | 0 | 26 | 0 | 0 | 0 | 0 |
| simple | 146 | 7 | 1 | 0 | 7 | 1 | 0.006494 | 0 | 0 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 330 | 230 | 154 | 154 | 3 | 3 |
| moderate | 275 | 147 | 154 | 154 | 0 | 0 |
| simple | 190 | 43 | 154 | 154 | 1 | 1 |

### Motivos finais por branch

| Branch | approval | revision\_limit | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 97 | 54 | 0 | 0 | 3 | 0 | 0 | 0 | 154 | 154 | 1 |
| moderate | 128 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 154 | 154 | 1 |
| simple | 146 | 7 | 0 | 0 | 1 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |
| attempt | evaluator | invalid\_response | 4 |

### Conclusões descritivas

- Histórico de tentativas disponível: 462/462 branches observadas.
- Ranking erros próprios por contagem: aggressive: 3/154 observadas (1.9%).
- Maior taxa de erros próprios: aggressive: 3/154 (1.9%).
- Ranking impacto propagado: nenhum erro registrado (462 branches observadas).
- Analyzer propagado (heurística): 0/154 documentos; impacto em 0 branches, não falhas independentes.
- Eventos operacionais: 4; tentativas com falha: 4; falhas finais de branch: 4 (não somar essas contagens).
- Limite de revisões: 87 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 150/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 150/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 150/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 0/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 0/154 documentos; média restrita aos valores conhecidos.

## nvidia/nemotron-3-nano-30b-a3b

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | approval | 15 | 154 |
| completed | revision\_limit | 130 | 154 |
| failed | invalid\_response | 9 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 14.62 | 154 | 154 | 0 | 1 | 2252 |
| input\_tokens | 4.516e+04 | 145 | 154 | 9 | 0.9416 | 6.548e+06 |
| output\_tokens | 8143 | 145 | 154 | 9 | 0.9416 | 1.181e+06 |
| total\_tokens | 5.33e+04 | 145 | 154 | 9 | 0.9416 | 7.729e+06 |
| elapsed\_time | 30.66 | 154 | 154 | 0 | 1 | 4722 |
| retry\_wait\_seconds | desconhecido | 0 | 154 | 154 | 0 | desconhecido |
| elapsed\_without\_backoff | desconhecido | 0 | 154 | 154 | 0 | desconhecido |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 145 | 9 | 0 | 0 | 0 |
| moderate | 154 | 154 | 0 | 145 | 9 | 0 | 0 | 0 |
| simple | 154 | 154 | 0 | 145 | 9 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 22 | 123 | 9 | 0 | 123 | 0 | 0 | 9 | 0.05844 |
| moderate | 80 | 65 | 9 | 0 | 65 | 0 | 0 | 9 | 0.05844 |
| simple | 77 | 68 | 9 | 0 | 68 | 0 | 0 | 9 | 0.05844 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 410 | 388 | 154 | 154 | 0 | 9 |
| moderate | 318 | 238 | 154 | 154 | 0 | 9 |
| simple | 321 | 244 | 154 | 154 | 0 | 9 |

### Motivos finais por branch

| Branch | approval | revision\_limit | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 22 | 123 | 0 | 0 | 9 | 0 | 0 | 0 | 154 | 154 | 1 |
| moderate | 80 | 65 | 0 | 0 | 9 | 0 | 0 | 0 | 154 | 154 | 1 |
| simple | 77 | 68 | 0 | 0 | 9 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |
| document | analyzer | invalid\_response | 9 |

### Conclusões descritivas

- Histórico de tentativas disponível: 462/462 branches observadas.
- Ranking erros próprios: nenhum erro registrado (462 branches observadas).
- Ranking impacto propagado por contagem: empate — aggressive: 9/154 observadas (5.8%); moderate: 9/154 observadas (5.8%); simple: 9/154 observadas (5.8%).
- Maior taxa de impacto propagado: empate — aggressive: 9/154 (5.8%); moderate: 9/154 (5.8%); simple: 9/154 (5.8%).
- Analyzer propagado (heurística): 9/154 documentos; impacto em 27 branches, não falhas independentes.
- Eventos operacionais: 9; tentativas com falha: 0; falhas finais de branch: 27 (não somar essas contagens).
- Limite de revisões: 256 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 145/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 145/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 145/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 0/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 0/154 documentos; média restrita aos valores conhecidos.

## Comparação conjunta entre runs (não pareada)

Modelo simplifier e run_id identificam cada execução. n e cobertura dos recursos referem-se aos documentos com valores conhecidos, não ao corpus completo.
Erros de branches são contagens registradas, separadas entre próprios e propagados. Cobertura do histórico informa a disponibilidade das listas de tentativas, não garante que todos os retries tenham sido registrados.

### Médias de recursos por documento

| Modelo | run\_id | Recurso | Média | n | Documentos | Ausentes | Cobertura |
| --- | --- | --- | --- | --- | --- | --- | --- |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | llm\_calls | 9.714 | 154 | 154 | 0 | 1 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | input\_tokens | 2.819e+04 | 111 | 154 | 43 | 0.7208 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | output\_tokens | 1.493e+04 | 111 | 154 | 43 | 0.7208 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | total\_tokens | 4.313e+04 | 111 | 154 | 43 | 0.7208 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | elapsed\_time | 364.2 | 154 | 154 | 0 | 1 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | retry\_wait\_seconds | desconhecido | 0 | 154 | 154 | 0 |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | elapsed\_without\_backoff | desconhecido | 0 | 154 | 154 | 0 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | llm\_calls | 11.32 | 154 | 154 | 0 | 1 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | input\_tokens | 2.402e+04 | 150 | 154 | 4 | 0.974 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | output\_tokens | 3404 | 150 | 154 | 4 | 0.974 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | total\_tokens | 2.742e+04 | 150 | 154 | 4 | 0.974 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | elapsed\_time | 91.12 | 154 | 154 | 0 | 1 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | retry\_wait\_seconds | desconhecido | 0 | 154 | 154 | 0 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | elapsed\_without\_backoff | desconhecido | 0 | 154 | 154 | 0 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | llm\_calls | 14.62 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | input\_tokens | 4.516e+04 | 145 | 154 | 9 | 0.9416 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | output\_tokens | 8143 | 145 | 154 | 9 | 0.9416 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | total\_tokens | 5.33e+04 | 145 | 154 | 9 | 0.9416 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | elapsed\_time | 30.66 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | retry\_wait\_seconds | desconhecido | 0 | 154 | 154 | 0 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | elapsed\_without\_backoff | desconhecido | 0 | 154 | 154 | 0 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | llm\_calls | 9.318 | 154 | 154 | 0 | 1 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | input\_tokens | 2.385e+04 | 148 | 154 | 6 | 0.961 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | output\_tokens | 1.401e+04 | 148 | 154 | 6 | 0.961 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | total\_tokens | 3.787e+04 | 148 | 154 | 6 | 0.961 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | elapsed\_time | 178.5 | 154 | 154 | 0 | 1 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | elapsed\_without\_backoff | 178.5 | 154 | 154 | 0 | 1 |

### Documentos: status registrados

| Modelo | run\_id | Documentos | partial | failed | n status conhecido | Cobertura status |
| --- | --- | --- | --- | --- | --- | --- |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | 154 | 36 | 7 | 154 | 1 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | 154 | 4 | 0 | 154 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | 154 | 0 | 9 | 154 | 1 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | 154 | 5 | 1 | 154 | 1 |


### Branches: erros registrados e limite de revisões

| Modelo | run\_id | Observadas | Esperadas | Cobertura branches | Erros próprios | Impacto propagado | revision\_limit | n histórico | Cobertura histórico | n motivos | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen/qwen3-32b | 73734703-0884-4d5f-9a9e-7f29e07ad877 | 462 | 462 | 1 | 42 | 21 | 30 | 462 | 1 | 462 | 1 |
| mistralai/mistral-nemo | b77b3852-6f60-4be8-b34f-beb544e68167 | 462 | 462 | 1 | 4 | 0 | 87 | 462 | 1 | 462 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 1eb45cfe-bc14-4f39-a045-2694439e76f8 | 462 | 462 | 1 | 0 | 27 | 256 | 462 | 1 | 462 | 1 |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | 462 | 462 | 1 | 5 | 3 | 11 | 462 | 1 | 462 | 1 |


## Limitações

Avisos de leitura/validação: 0 (detalhes no provenance retornado).
Ausências históricas de timing não são zeros. Não se estima tempo sem backoff nem tokens ausentes.
Denominadores esperados de branches abrangem somente documentos presentes em results, não o corpus completo.
