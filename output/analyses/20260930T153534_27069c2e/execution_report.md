# Relatório operacional offline

llm_calls conta invocações lógicas; retries técnicos não estão necessariamente contados.
Tempos em segundos. retry_wait_seconds mede backoff somente sem outra chamada ativa; elapsed_without_backoff exclui apenas esse backoff, não toda espera do provider.
total_tokens ausente pode ser derivado pela soma exata de input_tokens + output_tokens conhecidos (source=derived_input_output), não uma estimativa.
Estatísticas por documento observado nos results; não representam documentos ausentes da run.
Campos CSV vazios = desconhecidos. Somas conhecidas não são totais reais quando incompletas.
Categorias e estágios inferidos são heurísticos; mensagens brutas e IDs de documentos não são exibidos aqui.
Tentativas são eventos persistidos, não retries internos do provider. Falhas finais e impacto propagado não somam novos eventos quando já representados.
Comparações são descritivas, não causais e sem teste de significância. A comparação entre runs é não pareada: usa documentos observados em cada run, sem alinhamento de IDs ou amostras.

## liquid/lfm-2.5-2.6b:free

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | approval | 68 | 154 |
| completed | revision\_limit | 37 | 154 |
| partial | invalid\_response | 49 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 10.77 | 154 | 154 | 0 | 1 | 1659 |
| input\_tokens | 2.454e+04 | 105 | 154 | 49 | 0.6818 | 2.577e+06 |
| output\_tokens | 2.907e+04 | 105 | 154 | 49 | 0.6818 | 3.052e+06 |
| total\_tokens | 5.361e+04 | 105 | 154 | 49 | 0.6818 | 5.629e+06 |
| elapsed\_time | 227.4 | 154 | 154 | 0 | 1 | 3.501e+04 |
| retry\_wait\_seconds | 1.166 | 154 | 154 | 0 | 1 | 179.5 |
| elapsed\_without\_backoff | 226.2 | 154 | 154 | 0 | 1 | 3.483e+04 |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 141 | 13 | 0 | 0 | 0 |
| moderate | 154 | 154 | 0 | 134 | 20 | 0 | 0 | 0 |
| simple | 154 | 154 | 0 | 137 | 17 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 113 | 28 | 13 | 0 | 28 | 13 | 0.08442 | 0 | 0 |
| moderate | 123 | 11 | 20 | 0 | 11 | 20 | 0.1299 | 0 | 0 |
| simple | 125 | 12 | 17 | 0 | 12 | 17 | 0.1104 | 0 | 0 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 279 | 153 | 154 | 154 | 13 | 13 |
| moderate | 238 | 95 | 154 | 154 | 20 | 20 |
| simple | 236 | 94 | 154 | 154 | 17 | 17 |

### Motivos finais por branch

| Branch | approval | revision\_limit | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 113 | 28 | 0 | 0 | 13 | 0 | 0 | 0 | 154 | 154 | 1 |
| moderate | 123 | 11 | 0 | 0 | 20 | 0 | 0 | 0 | 154 | 154 | 1 |
| simple | 125 | 12 | 0 | 0 | 17 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |
| attempt | evaluator | invalid\_response | 49 |
| attempt | simplifier | invalid\_response | 1 |

### Conclusões descritivas

- Histórico de tentativas disponível: 462/462 branches observadas.
- Ranking erros próprios por contagem: moderate: 20/154 observadas (13.0%).
- Maior taxa de erros próprios: moderate: 20/154 (13.0%).
- Ranking impacto propagado: nenhum erro registrado (462 branches observadas).
- Analyzer propagado (heurística): 0/154 documentos; impacto em 0 branches, não falhas independentes.
- Eventos operacionais: 50; tentativas com falha: 50; falhas finais de branch: 50 (não somar essas contagens).
- Limite de revisões: 51 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 105/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 105/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 105/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 154/154 documentos; média restrita aos valores conhecidos.

## Comparação conjunta entre runs (não pareada)

Modelo simplifier e run_id identificam cada execução. n e cobertura dos recursos referem-se aos documentos com valores conhecidos, não ao corpus completo.
Erros de branches são contagens registradas, separadas entre próprios e propagados. Cobertura do histórico informa a disponibilidade das listas de tentativas, não garante que todos os retries tenham sido registrados.

### Médias de recursos por documento

| Modelo | run\_id | Recurso | Média | n | Documentos | Ausentes | Cobertura |
| --- | --- | --- | --- | --- | --- | --- | --- |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | llm\_calls | 10.77 | 154 | 154 | 0 | 1 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | input\_tokens | 2.454e+04 | 105 | 154 | 49 | 0.6818 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | output\_tokens | 2.907e+04 | 105 | 154 | 49 | 0.6818 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | total\_tokens | 5.361e+04 | 105 | 154 | 49 | 0.6818 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | elapsed\_time | 227.4 | 154 | 154 | 0 | 1 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | retry\_wait\_seconds | 1.166 | 154 | 154 | 0 | 1 |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | elapsed\_without\_backoff | 226.2 | 154 | 154 | 0 | 1 |

### Documentos: status registrados

| Modelo | run\_id | Documentos | partial | failed | n status conhecido | Cobertura status |
| --- | --- | --- | --- | --- | --- | --- |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | 154 | 49 | 0 | 154 | 1 |

### Branches: erros registrados e limite de revisões

| Modelo | run\_id | Observadas | Esperadas | Cobertura branches | Erros próprios | Impacto propagado | revision\_limit | n histórico | Cobertura histórico | n motivos | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| liquid/lfm-2.5-2.6b:free | 9b9ecf95-f926-466d-8908-f16f1f709da7 | 462 | 462 | 1 | 50 | 0 | 51 | 462 | 1 | 462 | 1 |

## Limitações

Avisos de leitura/validação: 0 (detalhes no provenance retornado).
Ausências históricas de timing não são zeros. Não se estima tempo sem backoff nem tokens ausentes.
Denominadores esperados de branches abrangem somente documentos presentes em results, não o corpus completo.
