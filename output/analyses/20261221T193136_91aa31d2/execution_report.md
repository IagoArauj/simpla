# Relatório operacional offline

llm_calls conta invocações lógicas; retries técnicos não estão necessariamente contados.
Tempos em segundos. retry_wait_seconds mede backoff somente sem outra chamada ativa; elapsed_without_backoff exclui apenas esse backoff, não toda espera do provider.
total_tokens ausente pode ser derivado pela soma exata de input_tokens + output_tokens conhecidos (source=derived_input_output), não uma estimativa.
Estatísticas por documento observado nos results; não representam documentos ausentes da run.
Campos CSV vazios = desconhecidos. Somas conhecidas não são totais reais quando incompletas.
Categorias e estágios inferidos são heurísticos; mensagens brutas e IDs de documentos não são exibidos aqui.
Tentativas são eventos persistidos, não retries internos do provider. Falhas finais e impacto propagado não somam novos eventos quando já representados.
Comparações são descritivas, não causais e sem teste de significância. A comparação entre runs é não pareada: usa documentos observados em cada run, sem alinhamento de IDs ou amostras.

## qwen/qwen3-32b

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | approval | 127 | 154 |
| completed | revision\_limit | 9 | 154 |
| failed | invalid\_response | 9 | 154 |
| failed | technical\_error | 9 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 3.078 | 154 | 154 | 0 | 1 | 474 |
| input\_tokens | 6321 | 136 | 154 | 18 | 0.8831 | 8.597e+05 |
| output\_tokens | 3781 | 136 | 154 | 18 | 0.8831 | 5.142e+05 |
| total\_tokens | 1.01e+04 | 136 | 154 | 18 | 0.8831 | 1.374e+06 |
| elapsed\_time | 133.8 | 154 | 154 | 0 | 1 | 2.061e+04 |
| retry\_wait\_seconds | 0.1267 | 154 | 154 | 0 | 1 | 19.5 |
| elapsed\_without\_backoff | 133.7 | 154 | 154 | 0 | 1 | 2.059e+04 |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 136 | 18 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 127 | 9 | 18 | 0 | 9 | 18 | 0.1169 | 0 | 0 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 237 | 92 | 154 | 154 | 18 | 18 |

### Motivos finais por branch

| Branch | approval | revision\_limit | no\_evaluation | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 127 | 9 | 0 | 0 | 9 | 9 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |
| attempt | evaluator | invalid\_response | 9 |
| attempt | evaluator | rate\_limit | 6 |
| attempt | evaluator | timeout | 3 |

### Conclusões descritivas

- Histórico de tentativas disponível: 154/154 branches observadas.
- Ranking erros próprios por contagem: aggressive: 18/154 observadas (11.7%).
- Maior taxa de erros próprios: aggressive: 18/154 (11.7%).
- Ranking impacto propagado: nenhum erro registrado (154 branches observadas).
- Analyzer propagado (heurística): 0/154 documentos; impacto em 0 branches, não falhas independentes.
- Eventos operacionais: 18; tentativas com falha: 18; falhas finais de branch: 18 (não somar essas contagens).
- Limite de revisões: 9 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 136/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 136/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 136/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 154/154 documentos; média restrita aos valores conhecidos.

## Comparação conjunta entre runs (não pareada)

Modelo simplifier e run_id identificam cada execução. n e cobertura dos recursos referem-se aos documentos com valores conhecidos, não ao corpus completo.
Erros de branches são contagens registradas, separadas entre próprios e propagados. Cobertura do histórico informa a disponibilidade das listas de tentativas, não garante que todos os retries tenham sido registrados.

### Médias de recursos por documento

| Modelo | run\_id | Recurso | Média | n | Documentos | Ausentes | Cobertura |
| --- | --- | --- | --- | --- | --- | --- | --- |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | llm\_calls | 3.078 | 154 | 154 | 0 | 1 |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | input\_tokens | 6321 | 136 | 154 | 18 | 0.8831 |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | output\_tokens | 3781 | 136 | 154 | 18 | 0.8831 |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | total\_tokens | 1.01e+04 | 136 | 154 | 18 | 0.8831 |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | elapsed\_time | 133.8 | 154 | 154 | 0 | 1 |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | retry\_wait\_seconds | 0.1267 | 154 | 154 | 0 | 1 |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | elapsed\_without\_backoff | 133.7 | 154 | 154 | 0 | 1 |

### Documentos: status registrados

| Modelo | run\_id | Documentos | partial | failed | n status conhecido | Cobertura status |
| --- | --- | --- | --- | --- | --- | --- |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | 154 | 0 | 18 | 154 | 1 |

### Branches: erros registrados e limite de revisões

| Modelo | run\_id | Observadas | Esperadas | Cobertura branches | Erros próprios | Impacto propagado | revision\_limit | n histórico | Cobertura histórico | n motivos | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen/qwen3-32b | 9f9ceb37-a0b8-44a1-8624-0511d8fd2f0b | 154 | 154 | 1 | 18 | 0 | 9 | 154 | 1 | 154 | 1 |

## Limitações

Avisos de leitura/validação: 0 (detalhes no provenance retornado).
Ausências históricas de timing não são zeros. Não se estima tempo sem backoff nem tokens ausentes.
Denominadores esperados de branches abrangem somente documentos presentes em results, não o corpus completo.
