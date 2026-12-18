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
| completed | content\_policy | 1 | 154 |
| completed | no\_evaluation | 150 | 154 |
| failed | invalid\_response | 3 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 1.974 | 154 | 154 | 0 | 1 | 304 |
| input\_tokens | 3980 | 151 | 154 | 3 | 0.9805 | 6.01e+05 |
| output\_tokens | 3616 | 151 | 154 | 3 | 0.9805 | 5.46e+05 |
| total\_tokens | 7596 | 151 | 154 | 3 | 0.9805 | 1.147e+06 |
| elapsed\_time | 23.68 | 154 | 154 | 0 | 1 | 3647 |
| retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 | 0 |
| elapsed\_without\_backoff | 23.68 | 154 | 154 | 0 | 1 | 3647 |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 151 | 3 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 0 | 0 | 154 | 0 | 0 | 0 | 0 | 3 | 0.01948 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 150 | 0 | 154 | 154 | 0 | 3 |

### Motivos finais por branch

| Branch | approval | revision\_limit | no\_evaluation | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 0 | 0 | 150 | 0 | 0 | 3 | 0 | 1 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |
| document | analyzer | invalid\_response | 3 |

### Conclusões descritivas

- Histórico de tentativas disponível: 154/154 branches observadas.
- Ranking erros próprios: nenhum erro registrado (154 branches observadas).
- Ranking impacto propagado por contagem: aggressive: 3/154 observadas (1.9%).
- Maior taxa de impacto propagado: aggressive: 3/154 (1.9%).
- Analyzer propagado (heurística): 3/154 documentos; impacto em 3 branches, não falhas independentes.
- Eventos operacionais: 3; tentativas com falha: 0; falhas finais de branch: 3 (não somar essas contagens).
- Limite de revisões: 0 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 151/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 151/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 151/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 154/154 documentos; média restrita aos valores conhecidos.

## Comparação conjunta entre runs (não pareada)

Modelo simplifier e run_id identificam cada execução. n e cobertura dos recursos referem-se aos documentos com valores conhecidos, não ao corpus completo.
Erros de branches são contagens registradas, separadas entre próprios e propagados. Cobertura do histórico informa a disponibilidade das listas de tentativas, não garante que todos os retries tenham sido registrados.

### Médias de recursos por documento

| Modelo | run\_id | Recurso | Média | n | Documentos | Ausentes | Cobertura |
| --- | --- | --- | --- | --- | --- | --- | --- |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | llm\_calls | 1.974 | 154 | 154 | 0 | 1 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | input\_tokens | 3980 | 151 | 154 | 3 | 0.9805 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | output\_tokens | 3616 | 151 | 154 | 3 | 0.9805 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | total\_tokens | 7596 | 151 | 154 | 3 | 0.9805 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | elapsed\_time | 23.68 | 154 | 154 | 0 | 1 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | elapsed\_without\_backoff | 23.68 | 154 | 154 | 0 | 1 |

### Documentos: status registrados

| Modelo | run\_id | Documentos | partial | failed | n status conhecido | Cobertura status |
| --- | --- | --- | --- | --- | --- | --- |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | 154 | 0 | 3 | 154 | 1 |

### Branches: erros registrados e limite de revisões

| Modelo | run\_id | Observadas | Esperadas | Cobertura branches | Erros próprios | Impacto propagado | revision\_limit | n histórico | Cobertura histórico | n motivos | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai/gpt-oss-120b | ed72cae3-b8a6-4cd4-91bc-43e48a9d25ce | 154 | 154 | 1 | 0 | 3 | 0 | 154 | 1 | 154 | 1 |

## Limitações

Avisos de leitura/validação: 0 (detalhes no provenance retornado).
Ausências históricas de timing não são zeros. Não se estima tempo sem backoff nem tokens ausentes.
Denominadores esperados de branches abrangem somente documentos presentes em results, não o corpus completo.
