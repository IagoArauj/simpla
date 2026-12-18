# Relatório operacional offline

llm_calls conta invocações lógicas; retries técnicos não estão necessariamente contados.
Tempos em segundos. retry_wait_seconds mede backoff somente sem outra chamada ativa; elapsed_without_backoff exclui apenas esse backoff, não toda espera do provider.
total_tokens ausente pode ser derivado pela soma exata de input_tokens + output_tokens conhecidos (source=derived_input_output), não uma estimativa.
Estatísticas por documento observado nos results; não representam documentos ausentes da run.
Campos CSV vazios = desconhecidos. Somas conhecidas não são totais reais quando incompletas.
Categorias e estágios inferidos são heurísticos; mensagens brutas e IDs de documentos não são exibidos aqui.
Tentativas são eventos persistidos, não retries internos do provider. Falhas finais e impacto propagado não somam novos eventos quando já representados.
Comparações são descritivas, não causais e sem teste de significância. A comparação entre runs é não pareada: usa documentos observados em cada run, sem alinhamento de IDs ou amostras.

## nvidia/nemotron-3-nano-30b-a3b \[893e6690-5a8f-49a1-a9eb-5b6c83309442\]

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | no\_evaluation | 154 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 1 | 154 | 154 | 0 | 1 | 154 |
| input\_tokens | 1230 | 154 | 154 | 0 | 1 | 1.894e+05 |
| output\_tokens | 455.2 | 154 | 154 | 0 | 1 | 7.011e+04 |
| total\_tokens | 1685 | 154 | 154 | 0 | 1 | 2.595e+05 |
| elapsed\_time | 2.091 | 154 | 154 | 0 | 1 | 322 |
| retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 | 0 |
| elapsed\_without\_backoff | 2.091 | 154 | 154 | 0 | 1 | 322 |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 154 | 0 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 0 | 0 | 154 | 0 | 0 | 0 | 0 | 0 | 0 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 0 | 154 | 154 | 0 | 0 |

### Motivos finais por branch

| Branch | approval | revision\_limit | no\_evaluation | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 0 | 0 | 154 | 0 | 0 | 0 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |

### Conclusões descritivas

- Histórico de tentativas disponível: 154/154 branches observadas.
- Ranking erros próprios: nenhum erro registrado (154 branches observadas).
- Ranking impacto propagado: nenhum erro registrado (154 branches observadas).
- Analyzer propagado (heurística): 0/154 documentos; impacto em 0 branches, não falhas independentes.
- Eventos operacionais: 0; tentativas com falha: 0; falhas finais de branch: 0 (não somar essas contagens).
- Limite de revisões: 0 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 154/154 documentos; média restrita aos valores conhecidos.

## nvidia/nemotron-3-nano-30b-a3b \[796be74a-fbd6-4daf-9e4f-a0ec8185da19\]

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | revision\_limit | 154 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 3 | 154 | 154 | 0 | 1 | 462 |
| input\_tokens | 4724 | 154 | 154 | 0 | 1 | 7.275e+05 |
| output\_tokens | 1285 | 154 | 154 | 0 | 1 | 1.979e+05 |
| total\_tokens | 6009 | 154 | 154 | 0 | 1 | 9.254e+05 |
| elapsed\_time | 6.34 | 154 | 154 | 0 | 1 | 976.4 |
| retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 | 0 |
| elapsed\_without\_backoff | 6.34 | 154 | 154 | 0 | 1 | 976.4 |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 154 | 0 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 0 | 0 | 154 | 0 | 154 | 0 | 0 | 0 | 0 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 462 | 0 | 154 | 154 | 0 | 0 |

### Motivos finais por branch

| Branch | approval | revision\_limit | no\_evaluation | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 0 | 154 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |

### Conclusões descritivas

- Histórico de tentativas disponível: 154/154 branches observadas.
- Ranking erros próprios: nenhum erro registrado (154 branches observadas).
- Ranking impacto propagado: nenhum erro registrado (154 branches observadas).
- Analyzer propagado (heurística): 0/154 documentos; impacto em 0 branches, não falhas independentes.
- Eventos operacionais: 0; tentativas com falha: 0; falhas finais de branch: 0 (não somar essas contagens).
- Limite de revisões: 154 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 154/154 documentos; média restrita aos valores conhecidos.

## nvidia/nemotron-3-nano-30b-a3b \[855bd403-9275-4898-9876-fe3a89a34e61\]

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | no\_evaluation | 149 | 154 |
| failed | invalid\_response | 5 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 1.968 | 154 | 154 | 0 | 1 | 303 |
| input\_tokens | 4013 | 149 | 154 | 5 | 0.9675 | 5.979e+05 |
| output\_tokens | 1560 | 149 | 154 | 5 | 0.9675 | 2.325e+05 |
| total\_tokens | 5573 | 149 | 154 | 5 | 0.9675 | 8.304e+05 |
| elapsed\_time | 7.647 | 154 | 154 | 0 | 1 | 1178 |
| retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 | 0 |
| elapsed\_without\_backoff | 7.647 | 154 | 154 | 0 | 1 | 1178 |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 149 | 5 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 0 | 0 | 154 | 0 | 0 | 0 | 0 | 5 | 0.03247 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 149 | 0 | 154 | 154 | 0 | 5 |

### Motivos finais por branch

| Branch | approval | revision\_limit | no\_evaluation | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 0 | 0 | 149 | 0 | 0 | 5 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |
| document | analyzer | invalid\_response | 5 |

### Conclusões descritivas

- Histórico de tentativas disponível: 154/154 branches observadas.
- Ranking erros próprios: nenhum erro registrado (154 branches observadas).
- Ranking impacto propagado por contagem: aggressive: 5/154 observadas (3.2%).
- Maior taxa de impacto propagado: aggressive: 5/154 (3.2%).
- Analyzer propagado (heurística): 5/154 documentos; impacto em 5 branches, não falhas independentes.
- Eventos operacionais: 5; tentativas com falha: 0; falhas finais de branch: 5 (não somar essas contagens).
- Limite de revisões: 0 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 149/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 149/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 149/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 154/154 documentos; média restrita aos valores conhecidos.

## nvidia/nemotron-3-nano-30b-a3b \[de32df6b-3a3b-41a8-934f-944318f85842\]

Documentos observados: 154; max_revisions configurado: 3.

| Status documento | Motivo | n | Documentos |
| --- | --- | --- | --- |
| completed | approval | 88 | 154 |
| completed | revision\_limit | 66 | 154 |

### Recursos por documento

| Recurso | Média | n | Documentos | Ausentes | Cobertura | Soma conhecida |
| --- | --- | --- | --- | --- | --- | --- |
| llm\_calls | 4.273 | 154 | 154 | 0 | 1 | 658 |
| input\_tokens | 8505 | 154 | 154 | 0 | 1 | 1.31e+06 |
| output\_tokens | 1977 | 154 | 154 | 0 | 1 | 3.044e+05 |
| total\_tokens | 1.048e+04 | 154 | 154 | 0 | 1 | 1.614e+06 |
| elapsed\_time | 10.82 | 154 | 154 | 0 | 1 | 1666 |
| retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 | 0 |
| elapsed\_without\_backoff | 10.82 | 154 | 154 | 0 | 1 | 1666 |

### Branches (esperadas por documento observado)

| Branch | Observadas | Esperadas | Ausentes | completed | failed | partial | cancelled | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 154 | 154 | 0 | 154 | 0 | 0 | 0 | 0 |

| Branch | approved | rejected | not\_evaluated | unknown | revision\_limit | Erros próprios | Taxa própria | Impacto propagado | Taxa propagada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 88 | 66 | 0 | 0 | 66 | 0 | 0 | 0 | 0 |

| Branch | Tentativas conhecidas | Rejeições em tentativas | Branches com histórico | Observadas | Falhas em tentativas | Falhas finais |
| --- | --- | --- | --- | --- | --- | --- |
| aggressive | 329 | 241 | 154 | 154 | 0 | 0 |

### Motivos finais por branch

| Branch | approval | revision\_limit | no\_evaluation | budget | technical\_error | invalid\_response | cancellation | content\_policy | unknown | Motivos conhecidos | Observadas | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aggressive | 88 | 66 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 154 | 154 | 1 |

### Eventos operacionais (classificação heurística)

| Escopo | Estágio | Categoria | Eventos |
| --- | --- | --- | --- |

### Conclusões descritivas

- Histórico de tentativas disponível: 154/154 branches observadas.
- Ranking erros próprios: nenhum erro registrado (154 branches observadas).
- Ranking impacto propagado: nenhum erro registrado (154 branches observadas).
- Analyzer propagado (heurística): 0/154 documentos; impacto em 0 branches, não falhas independentes.
- Eventos operacionais: 0; tentativas com falha: 0; falhas finais de branch: 0 (não somar essas contagens).
- Limite de revisões: 66 branches; rejeições de qualidade não são erros técnicos.
- Cobertura llm_calls: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura input_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura output_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura total_tokens: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_time: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura retry_wait_seconds: 154/154 documentos; média restrita aos valores conhecidos.
- Cobertura elapsed_without_backoff: 154/154 documentos; média restrita aos valores conhecidos.

## Comparação conjunta entre runs (não pareada)

Modelo simplifier e run_id identificam cada execução. n e cobertura dos recursos referem-se aos documentos com valores conhecidos, não ao corpus completo.
Erros de branches são contagens registradas, separadas entre próprios e propagados. Cobertura do histórico informa a disponibilidade das listas de tentativas, não garante que todos os retries tenham sido registrados.

### Médias de recursos por documento

| Modelo | run\_id | Recurso | Média | n | Documentos | Ausentes | Cobertura |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | llm\_calls | 1 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | input\_tokens | 1230 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | output\_tokens | 455.2 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | total\_tokens | 1685 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | elapsed\_time | 2.091 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | elapsed\_without\_backoff | 2.091 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | llm\_calls | 3 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | input\_tokens | 4724 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | output\_tokens | 1285 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | total\_tokens | 6009 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | elapsed\_time | 6.34 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | elapsed\_without\_backoff | 6.34 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | llm\_calls | 1.968 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | input\_tokens | 4013 | 149 | 154 | 5 | 0.9675 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | output\_tokens | 1560 | 149 | 154 | 5 | 0.9675 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | total\_tokens | 5573 | 149 | 154 | 5 | 0.9675 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | elapsed\_time | 7.647 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | elapsed\_without\_backoff | 7.647 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | llm\_calls | 4.273 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | input\_tokens | 8505 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | output\_tokens | 1977 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | total\_tokens | 1.048e+04 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | elapsed\_time | 10.82 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | retry\_wait\_seconds | 0 | 154 | 154 | 0 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | elapsed\_without\_backoff | 10.82 | 154 | 154 | 0 | 1 |

### Documentos: status registrados

| Modelo | run\_id | Documentos | partial | failed | n status conhecido | Cobertura status |
| --- | --- | --- | --- | --- | --- | --- |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | 154 | 0 | 0 | 154 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | 154 | 0 | 0 | 154 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | 154 | 0 | 5 | 154 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | 154 | 0 | 0 | 154 | 1 |

### Branches: erros registrados e limite de revisões

| Modelo | run\_id | Observadas | Esperadas | Cobertura branches | Erros próprios | Impacto propagado | revision\_limit | n histórico | Cobertura histórico | n motivos | Cobertura motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nvidia/nemotron-3-nano-30b-a3b | 893e6690-5a8f-49a1-a9eb-5b6c83309442 | 154 | 154 | 1 | 0 | 0 | 0 | 154 | 1 | 154 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 796be74a-fbd6-4daf-9e4f-a0ec8185da19 | 154 | 154 | 1 | 0 | 0 | 154 | 154 | 1 | 154 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | 855bd403-9275-4898-9876-fe3a89a34e61 | 154 | 154 | 1 | 0 | 5 | 0 | 154 | 1 | 154 | 1 |
| nvidia/nemotron-3-nano-30b-a3b | de32df6b-3a3b-41a8-934f-944318f85842 | 154 | 154 | 1 | 0 | 0 | 66 | 154 | 1 | 154 | 1 |

## Limitações

Avisos de leitura/validação: 0 (detalhes no provenance retornado).
Ausências históricas de timing não são zeros. Não se estima tempo sem backoff nem tokens ausentes.
Denominadores esperados de branches abrangem somente documentos presentes em results, não o corpus completo.
