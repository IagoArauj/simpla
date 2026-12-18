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

## Comparação conjunta entre runs (não pareada)

Modelo simplifier e run_id identificam cada execução. n e cobertura dos recursos referem-se aos documentos com valores conhecidos, não ao corpus completo.
Erros de branches são contagens registradas, separadas entre próprios e propagados. Cobertura do histórico informa a disponibilidade das listas de tentativas, não garante que todos os retries tenham sido registrados.

### Médias de recursos por documento

| Modelo | run\_id | Recurso | Média | n | Documentos | Ausentes | Cobertura |
| --- | --- | --- | --- | --- | --- | --- | --- |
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
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | 154 | 5 | 1 | 154 | 1 |

### Branches: erros registrados e limite de revisões

| Modelo | run\_id | Observadas | Esperadas | Cobertura branches | Erros próprios | Impacto propagado | revision\_limit | n histórico | Cobertura histórico | n motivos | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai/gpt-oss-120b | 1b4433d4-5f73-465e-8050-a42f84bc51e2 | 462 | 462 | 1 | 5 | 3 | 11 | 462 | 1 | 462 | 1 |

## Limitações

Avisos de leitura/validação: 0 (detalhes no provenance retornado).
Ausências históricas de timing não são zeros. Não se estima tempo sem backoff nem tokens ausentes.
Denominadores esperados de branches abrangem somente documentos presentes em results, não o corpus completo.
