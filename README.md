# SIMPLA: Sistema Inteligente Multiagente para Linguagem Acessível

Workflow para analisar, simplificar e avaliar textos em português brasileiro. O SIMPLA gera as versões configuradas para cada documento e revisa automaticamente versões rejeitadas pelo avaliador, quando ativo. O baseline single-agent reutiliza o nó de simplificação do mesmo grafo.

## Como o workflow funciona

Para cada documento do corpus, o sistema executa estas etapas:

1. **Análise linguística e de segurança**: identifica dificuldades de compreensão, informações que devem ser preservadas e conteúdo que não pode ser simplificado. Caso o texto de entrada não possa ser simplificado por conter um conteúdo com discurso de ódio, o sistema retornará o motivo.
2. **Simplificação em paralelo**: gera uma versão para cada ramo presente em `workflow.branches`.
3. **Avaliação**: verifica preservação semântica, legibilidade, coerência e adequação ao público.
4. **Revisão**: uma versão rejeitada volta ao simplificador com o feedback do avaliador, até atingir aprovação ou o limite configurado.
5. **Persistência**: salva resultados, tentativas, uso de tokens, manifesto e metadados da execução.

Os ramos fornecidos nas configurações de exemplo são:

| Ramo | Público-alvo | Intensidade |
|---|---|---|
| `simple` | Estudantes, acadêmicos e profissionais da área | Leve |
| `moderate` | Jornalistas e profissionais de comunicação | Moderada |
| `aggressive` | Público geral | Forte |

Público-alvo e intensidade são configurações independentes e podem ser alterados sem modificar os nós do workflow.

## Requisitos

- Python 3.12 ou superior
- [uv](https://docs.astral.sh/uv/)
- Credencial do provider escolhido, quando a execução usar uma API externa
- NILC-Metrix, somente para o cálculo opcional das métricas externas

Instale as dependências com:

```sh
uv sync
```

## Estrutura do projeto

```text
core/
  schemas.py                 Contratos Pydantic versionados
  simplificacao.py           Construção e execução do LangGraph
  graph.png                  Visualização do workflow
  workflow/state.py          Estado interno do LangGraph
config.py                    Carregamento YAML, manifesto e retomada
configs/
  openrouter.yaml            Configuração para OpenRouter
  baseline_porsimplessent.yaml   Baseline single-agent no PorSimplesSent
  openrouter_porsimplessent_gptoss.yaml  SIMPLA no PorSimplesSent com GPT-OSS
  openrouter_porsimplessent_nemotron.yaml  PorSimplesSent com NVIDIA Nemotron 3 Nano
  openrouter_porsimplessent_mistral_nemo.yaml  PorSimplesSent com Mistral Nemo
  hpc.yaml                   Modelo de configuração para ambiente HPC
prompts/
  analisador.txt
  simplificador.txt
  avaliador.txt
input/
  corpus.json
tests/                       Testes sem consumo de API
main.py                      Interface de linha de comando
experiments/run_baseline.py  Entrada para o baseline single-agent
compute_metrics.py           Cálculo de métricas sobre os resultados
```

## Credenciais

As credenciais devem ser fornecidas pelo ambiente. Elas não são aceitas nos arquivos YAML, não aparecem na configuração efetiva e não são gravadas no manifesto ou nos logs.

Exemplo de `.env` para OpenRouter:

```dotenv
OPENROUTER_API_KEY=seu_token
```

O arquivo `.env` é ignorado pelo Git. Para carregá-lo com `uv`:

```sh
uv run --env-file .env main.py --config configs/openrouter.yaml
```

## Configuração

Os arquivos YAML definem:

- caminho do corpus;
- campos usados como identificador e texto;
- diretório de execução;
- nomes dos arquivos de resultado;
- limite de revisões;
- público-alvo e intensidade de cada ramo;
- caminhos dos prompts;
- modelo, provider, URL, timeout, parâmetros de geração e tentativas técnicas de cada papel.

Há três papéis de modelo:

- `analyzer`: análise linguística e de segurança;
- `simplifier`: geração e revisão das versões simplificadas;
- `evaluator`: auditoria da qualidade das versões.

Exemplo para OpenRouter:

```yaml
models:
  analyzer:
    name: qwen/qwen3-32b
    provider: openrouter
    base_url: https://openrouter.ai/api/v1
    api_key_env: OPENROUTER_API_KEY
    request_timeout_seconds: 60
    technical_retries: 2
    retry_backoff_seconds: 0.5
    temperature: 0.1
    max_tokens: 4096
    top_p: 1.0
    supports_structured_output: false
  simplifier:
    name: qwen/qwen3-32b
    provider: openrouter
    base_url: https://openrouter.ai/api/v1
    api_key_env: OPENROUTER_API_KEY
    request_timeout_seconds: 60
    technical_retries: 2
    retry_backoff_seconds: 0.5
    temperature: 0.3
    max_tokens: 4096
    top_p: 1.0
    supports_structured_output: false
  evaluator:
    name: qwen/qwen3-32b
    provider: openrouter
    base_url: https://openrouter.ai/api/v1
    api_key_env: OPENROUTER_API_KEY
    request_timeout_seconds: 60
    technical_retries: 2
    retry_backoff_seconds: 0.5
    temperature: 0.0
    max_tokens: 4096
    top_p: 1.0
    supports_structured_output: false
```

`api_key_env` contém somente o nome da variável de ambiente, nunca o valor da credencial. Chaves desconhecidas e valores inválidos são rejeitados antes de qualquer chamada ao modelo.

Para modelos de raciocínio opcional, `reasoning_effort` aceita `none`, `minimal`, `low`, `medium`, `high`, `xhigh` ou `max`. No OpenRouter, `none` envia `reasoning: {effort: none}` e impede que o raciocínio interno consuma o limite destinado à resposta final. Não use `none` em modelos cujo raciocínio seja obrigatório.

### Providers de modelo

O workflow não instancia modelos diretamente. Uma fábrica cria um cliente para cada papel antes do processamento do corpus, e todos os nós usam a mesma interface normalizada.

Providers disponíveis:

- `openrouter`: usa a API OpenAI-compatible do OpenRouter e exige uma credencial indicada por `api_key_env`;
- `openai_compatible`: usa um endpoint local ou remoto compatível com a API OpenAI; a autenticação é opcional;
- `simulated`: fornece respostas programadas e falhas controladas somente para testes.

Para um endpoint local, use por exemplo:

```yaml
models:
  analyzer:
    name: modelo-local
    provider: openai_compatible
    base_url: http://localhost:8000/v1
    api_key_env: null
    request_timeout_seconds: 120
    technical_retries: 1
    retry_backoff_seconds: 1.0
    temperature: 0.1
    max_tokens: 4096
    top_p: 1.0
    supports_structured_output: false
```

Repita a configuração para `simplifier` e `evaluator`, ajustando modelo e parâmetros quando necessário.

`technical_retries` controla somente repetições de falhas temporárias do endpoint, como timeout, indisponibilidade e limite de taxa. Falhas de autenticação ou configuração não são repetidas. As tentativas internas do SDK permanecem desativadas para evitar multiplicação de chamadas.

`workflow.max_revisions` tem outra finalidade: controla quantas versões um ramo pode gerar quando o avaliador rejeita a qualidade da simplificação.

Quando `supports_structured_output` é `true`, o adaptador solicita saída estruturada nativa ao backend. Quando ela está desabilitada ou indisponível, o sistema faz parsing do JSON textual e valida o resultado com o mesmo schema Pydantic.

### Resolução de caminhos

Caminhos relativos no YAML e na CLI são resolvidos a partir da raiz do projeto. O resultado não depende do diretório a partir do qual o comando foi iniciado.

### Precedência

A configuração efetiva usa esta precedência, da maior para a menor:

1. opções da CLI;
2. variáveis de ambiente `LSG_*`;
3. arquivo YAML informado por `--config`.

### Variáveis de ambiente

Variáveis gerais:

- `LSG_MODEL`
- `LSG_CORPUS_PATH`
- `LSG_EXECUTION_DIR`
- `LSG_MAX_REVISIONS`
- `LSG_ANALYZER_PROMPT`
- `LSG_SIMPLIFIER_PROMPT`
- `LSG_EVALUATOR_PROMPT`

Variáveis por papel:

- `LSG_ANALYZER_MODEL`
- `LSG_SIMPLIFIER_MODEL`
- `LSG_EVALUATOR_MODEL`
- `LSG_<PAPEL>_PROVIDER`
- `LSG_<PAPEL>_BASE_URL`
- `LSG_<PAPEL>_API_KEY_ENV`
- `LSG_<PAPEL>_TIMEOUT_SECONDS`
- `LSG_<PAPEL>_TEMPERATURE`
- `LSG_<PAPEL>_TECHNICAL_RETRIES`
- `LSG_<PAPEL>_RETRY_BACKOFF_SECONDS`
- `LSG_<PAPEL>_MAX_TOKENS`
- `LSG_<PAPEL>_TOP_P`
- `LSG_<PAPEL>_REASONING_EFFORT`
- `LSG_<PAPEL>_SUPPORTS_STRUCTURED_OUTPUT`

`LSG_<PAPEL>_MAX_RETRIES` continua aceito como alias legado de `LSG_<PAPEL>_TECHNICAL_RETRIES`.

Variáveis de público:

- `LSG_SIMPLE_TARGET_AUDIENCE`
- `LSG_MODERATE_TARGET_AUDIENCE`
- `LSG_AGGRESSIVE_TARGET_AUDIENCE`

## Execução

### Baseline single-agent

```sh
uv run --env-file .env python -m experiments.run_baseline
```

O comando exige `workflow.type: singleagent` e usa `configs/baseline_porsimplessent.yaml` por padrão. Aceita `--config`, `--model`, `--corpus`, `--output-dir` e `--run-id ... --resume` como o executor principal. O YAML de exemplo usa GPT-OSS-120B pelo OpenRouter e grava em `output/porsimplessent-baseline-runs/<run_id>/`.

Em `singleagent`, configure apenas `models.simplifier` e `prompts.simplifier: prompts/simplificador_single_agent.txt`. Cada ramo ativo recebe uma chamada lógica de geração com o texto original, o público-alvo e a intensidade; não há análise, feedback ou revisão. Retentativas técnicas do provider continuam possíveis. Uma saída válida é registrada como `completed`, `not_evaluated` e `no_evaluation`, não como aprovada.

### Baseline iterativo: autorrevisão

```sh
uv run --env-file .env python -m experiments.run_iterative_baseline \
  --config configs/baseline_iterative_porsimplessent_gptoss.yaml
```

O experimento usa `workflow.type: singleagent_iterative` e só instancia `models.simplifier`. A primeira chamada recebe o mesmo prompt e as mesmas entradas do baseline. Nas seguintes, o mesmo modelo recebe o original, a versão imediatamente anterior e uma instrução fixa de revisão: melhorar a clareza sem mudar o sentido, ou manter a versão anterior se não houver uma melhoria segura. O prompt de sistema não muda, não há treinamento e não há analisador nem avaliador. O orçamento é fixo mesmo se duas versões forem iguais: `max_revisions: 3` conta a geração inicial e duas revisões.

Configs do PorSimplesSent no OpenRouter, todas no nível `aggressive`: [GPT-OSS-120B](configs/baseline_iterative_porsimplessent_gptoss.yaml), [Qwen3-32B](configs/baseline_iterative_porsimplessent_qwen.yaml), [Mistral NeMo](configs/baseline_iterative_porsimplessent_mistral_nemo.yaml) e [Nemotron 3 Nano](configs/baseline_iterative_porsimplessent_nemotron.yaml).

Em `results.jsonl`, `branches[].attempts` guarda cada versão, em ordem, e `final_text` contém a última. Uma run bem-sucedida termina com `revision_limit` e `not_evaluated`, não com aprovação. Se uma revisão falhar, as versões anteriores ficam registradas, mas o ramo fica com status de falha; o último rascunho não conta como uma revisão concluída.

Para medir o ganho dentro da mesma run, compare `attempts[0].simplified_text` e `final_text` nos ramos concluídos, pareando por `document_id` e `branch_id`. O `run_metrics.sh` mede a versão final. Para medir também um controle de uma única geração com as mesmas configurações de modelo, rode o mesmo YAML em outra run com `--max-revisions 1` e passe as duas pastas separadamente ao `run_metrics.sh`. Uma nova geração pode diferir da versão inicial da run iterativa devido à amostragem.

### REI-01: robustez do avaliador (`evaluator_robustness`)

Os YAMLs `configs/evaluator_robustness_{qwen,gptoss,nemotron,mistral_nemo}.yaml` referenciam diretamente a configuração A2 correspondente. Só o cliente `evaluator` é criado. A carga de A2 usa os parâmetros do arquivo (sem overrides `LSG_*`); `OPENROUTER_API_KEY` continua vindo do ambiente. O experimento usa `output/rei/variantes_completas.csv` local, sem gerar textos. Não rode `run_metrics.sh` nessas pastas.

Cada chamada recebe o prompt original `prompts/avaliador.txt` e a mensagem A2 do ramo `aggressive`: público geral, intensidade `strong`, original e candidata. Não inclui análise, IDs, rótulos, outras referências nem histórico. Não há geração, reconsideração ou revisão. **Somente `--execute` autoriza o envio dos pares ao OpenRouter e pode gerar custos.** A partir da raiz do projeto:

```sh
# Validar os quatro planos, sem chave, sem gravação nem inferência
for model in qwen gptoss nemotron mistral_nemo; do
  uv run python -m experiments.run_evaluator_robustness \
    --config "configs/evaluator_robustness_${model}.yaml" --dry-run
done

# Piloto pago: até 10 perturbações e os C00 correspondentes (até 20 chamadas)
uv run --env-file .env python -m experiments.run_evaluator_robustness \
  --config configs/evaluator_robustness_qwen.yaml \
  --categories P01 P02 --limit 10 --include-c00 --seed 42 --workers 2 --execute

# Runs completas pagas: 1.117 avaliações por modelo, 4.468 no total, fora retries
for model in qwen gptoss nemotron mistral_nemo; do
  uv run --env-file .env python -m experiments.run_evaluator_robustness \
    --config "configs/evaluator_robustness_${model}.yaml" --execute || break
done

# Retomar a run completa Qwen; substituir UUID_DA_RUN pelo UUID impresso
uv run --env-file .env python -m experiments.run_evaluator_robustness \
  --config configs/evaluator_robustness_qwen.yaml --run-id UUID_DA_RUN --resume --execute
```

O filtro `--categories` vem antes do embaralhamento (`--seed`, padrão 42; `shuffle_seed: null` no YAML preserva a ordem) e do `--limit` global. `--include-c00` acrescenta controles faltantes depois do limite, sem duplicar variantes. `--workers` controla chamadas em paralelo (padrão 1). Para retomar um piloto, repita todos os parâmetros originais. A retomada valida configuração, seleção, hashes do arquivo e do prompt. Um piloto e uma run completa são execuções independentes, não extensões da mesma amostra.

Em `output/rei/evaluator_robustness/<modelo>/<run_id>/`, `manifest.json` identifica o plano e o commit; `results.jsonl` guarda vereditos, `EvaluationResult` e justificativas; `metadata_per_text.csv` e `summary.json` acompanham as chamadas e a cobertura. A latência inclui retries técnicos; `llm_calls` conta invocações lógicas, não solicitações HTTP. Tokens desconhecidos ficam nulos. Respostas inválidas e falhas técnicas são `failed/not_evaluated`. A retomada pula **todos** os registros persistidos, inclusive falhas, e só submete pendências. Ctrl+C interrompe o agendamento e aguarda chamadas em andamento. Uma queda abrupta antes de gravar uma resposta pode exigir nova chamada. Não publique os arquivos: justificativas podem citar trechos dos textos.

#### Análise offline

Informe uma pasta por modelo, com o mesmo CSV, prompt e ramo. O cruzamento opcional `--metrics` usa `document_id` e `variant_id`, confere categoria e hash da candidata e não recalcula métricas. Remova essa opção para analisar só o avaliador.

```sh
uv run --extra analysis python -m experiments.analyze_evaluator_robustness \
  --run-dir \
    output/rei/evaluator_robustness/qwen/UUID_QWEN \
    output/rei/evaluator_robustness/gptoss/UUID_GPTOSS \
    output/rei/evaluator_robustness/nemotron/UUID_NEMOTRON \
    output/rei/evaluator_robustness/mistral_nemo/UUID_MISTRAL \
  --metrics output/rei/analise/metricas.csv --bootstrap 2000 --seed 42
```

A análise cria `output/rei/evaluator_robustness/analyses/<timestamp>_<id>/`:

- `resumo.md` e `resumo.csv`: cobertura = decisões válidas / variantes selecionadas, inclusive pendências no denominador. Aprovação, rejeição e rejeição semântica usam apenas respostas válidas. IC 95% percentil por reamostragem de documentos inteiros no grupo; `*_ci_n` informa réplicas com denominador definido. Use `--bootstrap 0` para desativar.
- `variantes.csv`: resultados por ID, FP/FN e métricas opcionais. Positivo previsto = rejeição com `omission`, `distortion`, `hallucination` ou `technical_term_loss`. Outros tipos isolados não contam como sinal semântico. P01–P08 são positivos esperados e C00/C02 negativos esperados, **não anotações humanas**. C01 e C03 são descritivos, sem matriz de confusão. Para categorias isoladas, campos não estimáveis ficam vazios. `Pxx_vs_C00_C02` combina cada categoria com os controles negativos disponíveis para estimar precisão e F1; esses contrastes reutilizam controles e não devem ser somados. `P_vs_C00_C02` é o agregado sem duplicação.
- `tipos_issues.csv` e `issues.csv`: distribuição por ocorrência e justificativas. Rejeição semântica genérica não comprova que o agente identificou a edição introduzida. A coluna `specific_detection_review` fica vazia para inspeção independente dos trechos e correções frente à alteração real.
- `mudancas_c00.csv` e `resumo_mudancas.csv`: mudanças no veredito e no sinal semântico (−1, 0, +1) contra a C00 do mesmo documento. Pares sem duas decisões válidas são sinalizados e não entram nas mudanças.
- `concordancia.csv`: proporção de concordância e κ de Cohen por par de modelos e categoria, para o veredito e para o sinal semântico, apenas em variantes comuns válidas. O κ fica vazio se indefinido.

### Selecionar ramos e executar ablações

Remova os ramos indesejados da lista `workflow.branches`, deixando pelo menos um. Por exemplo, para executar somente `aggressive` e sem avaliador, substitua o bloco `workflow` de um YAML do SIMPLA por:

```yaml
workflow:
  type: multiagent
  analyzer_enabled: true
  evaluator_enabled: false
  branches:
    - branch_id: aggressive
      target_audience: "Público geral"
      intensity: strong
```

Em `multiagent`, ambos os papéis são habilitados por padrão; YAMLs antigos sem `type` continuam usando esse modo. Configure `analyzer_enabled: false` para remover o analisador, inclusive sua etapa de triagem de conteúdo. Configure `evaluator_enabled: false` para remover a avaliação e as revisões; nesse caso `max_revisions` não afeta o fluxo. Os modelos e prompts desativados podem ser omitidos. Em `singleagent` e `singleagent_iterative`, os dois papéis ficam necessariamente desativados.

Somente os ramos configurados são executados e registrados. `metrics.analyze` lê a seleção do manifesto, e `metrics.paired` aceita a pasta do novo baseline em `--single-results` e compara os mesmos níveis das duas arquiteturas. Baseline e ablações sem avaliador não entram no recorte `--approved-only`. Mudanças de arquitetura, ramos ou papéis ativos exigem uma nova run, não `--resume` da configuração anterior.

### Usar os modelos definidos no YAML

```sh
uv run --env-file .env main.py --config configs/openrouter.yaml
```

### Sobrescrever o modelo dos três papéis

O argumento `--model` aplica o mesmo modelo ao analisador, simplificador e avaliador:

```sh
uv run --env-file .env main.py \
  --config configs/openrouter.yaml \
  --model qwen/qwen3-32b
```

### Usar modelos diferentes por papel

Defina os modelos diretamente no YAML ou use variáveis de ambiente:

```sh
LSG_ANALYZER_MODEL=modelo-analisador \
LSG_SIMPLIFIER_MODEL=modelo-simplificador \
LSG_EVALUATOR_MODEL=modelo-avaliador \
uv run --env-file .env main.py --config configs/openrouter.yaml
```

### Outras opções

```sh
uv run main.py --help
```

As opções incluem:

- `--config`: arquivo YAML;
- `--model`: modelo para os três papéis;
- `--corpus`: caminho alternativo para o corpus;
- `--output-dir`: diretório-base das execuções;
- `--max-revisions`: limite de tentativas por ramo;
- `--run-id`: identificador de uma execução;
- `--resume`: retomada de uma execução existente.

### Santos Dumont (Slurm + Ray + vLLM)

A pasta [`santos_dumont/`](santos_dumont/README.md) contém um job multinó para executar somente o pipeline de simplificação, sem frontend ou cálculo de métricas. A partir da raiz do projeto no cluster:

```bash
sbatch santos_dumont/submit.sbatch
```

Antes de submeter, execute `bash santos_dumont/prepare_env.sh` em um nó de login Linux com internet. O script instala o extra UV `hpc` com `uv sync --locked --extra hpc --no-dev --python 3.12` no `.venv` compartilhado. Esse extra é separado de `metrics`; não use `--all-extras` nesse ambiente.

Usa quatro nós GPU, o `.venv` previamente preparado e pesos locais de Qwen3-32B. Nos nós de computação, UV e Hugging Face ficam em modo offline e nenhuma dependência é instalada. O pipeline inicia uma única vez, no head, após verificar o cluster Ray e o endpoint vLLM. Consulte o README da pasta para caminhos, topologia TP/PP, dependências GPU, logs e retomada.

## Corpus

Cada item deve conter pelo menos um identificador e um texto. Os nomes desses campos são definidos no YAML.

Exemplo com os campos padrão:

```json
[
  {
    "id": "DOC-001",
    "juridico": "Texto que será simplificado."
  }
]
```

O sistema preserva o identificador configurado como `document_id` e calcula um hash SHA-256 do conteúdo. Identificadores inteiros, como `production_id`, são normalizados para texto. Entradas malformadas falham antes da inicialização dos modelos.

Também são aceitos corpora JSONL, com um documento JSON por linha. Para executar o corpus PorSimplesSent com OpenRouter:

```sh
uv run --env-file .env main.py \
  --config configs/openrouter_porsimplessent.yaml
```

Essa configuração usa `production_id` como identificador, `original_text` como entrada do workflow e grava os resultados em `output/porsimplessent-runs/`.

Há também configurações específicas para os modelos NVIDIA Nemotron 3 Nano e Mistral Nemo:

```sh
uv run --env-file .env main.py \
  --config configs/openrouter_porsimplessent_nemotron.yaml
```

```sh
uv run --env-file .env main.py \
  --config configs/openrouter_porsimplessent_mistral_nemo.yaml
```

As duas configurações solicitam saída estruturada nativa do analisador e do avaliador. O simplificador continua configurado para texto livre porque esse nó deve retornar apenas o texto simplificado, sem um schema JSON. A configuração do Nemotron também desativa seu raciocínio opcional com `reasoning_effort: none`, evitando respostas vazias ou interrompidas depois de consumir o limite com tokens de raciocínio. Cada modelo grava resultados em um diretório próprio para evitar misturar execuções.

## Resultados e manifesto

Cada execução recebe um `run_id` e cria o diretório:

```text
<execution.directory>/<run_id>/
```

Arquivos gerados:

- `manifest.json`: configuração efetiva, commit Git, hash do corpus, hashes dos prompts, versões dos schemas e dependências;
- `results.jsonl`: resultado validado de cada documento;
- `metadata_per_text.csv`: tempo, tokens e chamadas por documento;
- `summary.json`: totais acumulados da execução.

Cada ramo registra:

- público-alvo e intensidade;
- status de execução;
- veredito de qualidade;
- motivo de término;
- texto final;
- tentativas;
- identificadores das chamadas;
- feedbacks e erros estruturados.

Uma execução técnica pode terminar corretamente e ainda produzir uma versão rejeitada por qualidade ao atingir o limite de revisões.

Os adaptadores normalizam o conteúdo, o identificador da requisição, o motivo de término e o uso de tokens. Quando o backend não informa uso, os campos correspondentes são persistidos como `null`; eles não são convertidos em zero medido. O CSV deixa esses campos vazios e o resumo mantém `null` se qualquer documento tiver uso desconhecido.

### Tempos por documento

O CSV `metadata_per_text.csv` e o console apresentam os tempos em segundos:

- `elapsed_time`: tempo total da execução do grafo, medido com `time.perf_counter`, incluindo retries e backoff;
- `retry_wait_seconds`: tempo em que pelo menos uma chamada dos clientes do documento está em backoff e **nenhuma outra chamada está ativa**. Intervalos sobrepostos são contabilizados uma única vez; backoff simultâneo a uma chamada ativa não é descontado;
- `elapsed_without_backoff`: `max(0, elapsed_time - retry_wait_seconds)`, calculado antes do arredondamento para quatro casas decimais.

As duas novas colunas são acrescentadas ao final do CSV. O acompanhamento envolve os clientes analisador, simplificador e avaliador durante a execução do grafo de cada documento. Esses tempos não alteram os resultados JSONL nem os schemas.

**O tempo sem esse backoff não é tempo de inferência pura**: continua incluindo chamadas que falharam, rede, processamento local e coordenação do workflow. Ele exclui somente o backoff sem chamadas ativas observado pelo acompanhamento.

## Retomada

Use o mesmo `run_id` e a mesma configuração efetiva:

```sh
uv run --env-file .env main.py \
  --config configs/openrouter.yaml \
  --run-id UUID_DA_EXECUCAO \
  --resume
```

Repita na retomada os overrides usados na execução inicial, incluindo `--model`, quando aplicável.

A retomada é recusada se houver mudança incompatível em:

- configuração efetiva;
- corpus;
- prompts;
- versões dos schemas.

Documentos já presentes em `results.jsonl` não são processados novamente. O hash de cada documento também é conferido.

Na retomada, o cabeçalho legado conhecido de `metadata_per_text.csv` é migrado automaticamente para acrescentar `retry_wait_seconds` e `elapsed_without_backoff`. A migração preserva os valores das linhas anteriores e deixa as duas novas colunas **vazias no histórico**: esses tempos são desconhecidos, não zero, e não podem ser reconstruídos a partir do tempo total. A gravação usa um arquivo temporário no mesmo diretório e substituição atômica; cabeçalhos desconhecidos ou linhas legadas malformadas são recusados sem sobrescrever o arquivo original.

## Testes

A suíte usa o provider simulado e implementações locais falsas dos endpoints. Ela não acessa APIs externas.

Execute:

```sh
uv run pytest
```

Os testes verificam:

- importação das dependências de runtime;
- validação dos schemas;
- precedência da configuração;
- rejeição de chaves desconhecidas;
- ausência de credenciais no manifesto;
- compatibilidade de retomada;
- fábrica de clientes, parâmetros explícitos e modelos por papel;
- retries apenas para falhas transitórias;
- integração dos tempos de backoff com o CSV e o console, migração atômica de metadados legados e preservação de históricos desconhecidos (`tests/test_retry_metadata.py`);
- falhas de autenticação sem repetição;
- parsing e validação de saída estruturada;
- execução dos mesmos nós com OpenRouter, endpoint local e simulador;
- preservação de uso de tokens desconhecido;
- aprovação e limite de revisões;
- conclusão parcial;
- bloqueio de conteúdo antes da simplificação;
- leitura de resultados JSONL pelas métricas;
- disponibilidade das opções da CLI.

## Métricas

### Análise conjunta e gráficos em lote

`metrics.analyze` lê os manifestos, resultados e métricas já calculadas para produzir gráficos por execução, gráficos comparativos e tabelas Markdown com médias e número de observações. Não chama modelos nem recalcula métricas.

```sh
uv sync --extra analysis --python 3.12
uv run --extra analysis --python 3.12 python -m metrics.analyze \
  --run-dir \
    output/porsimplessent-runs/73734703-0884-4d5f-9a9e-7f29e07ad877 \
    output/porsimplessent-runs/6eea9265-437d-4e9c-bc16-dcd0a94cbcb8
```

A saída fica em uma nova pasta `output/analyses/<timestamp>_<id>/`, com `means.md`, CSVs, PNGs e um `manifest.json` que registra criação, pastas e hashes dos arquivos usados. Use `--no-plots` para gerar apenas tabelas e testes estatísticos. Consulte [metrics/ANALYSIS.md](metrics/ANALYSIS.md) para critérios de comparação, fontes opcionais e interpretação dos gráficos.

As novas análises incluem também `execution_report.md` e CSVs com médias de chamadas, tokens e tempos (incluindo tempo sem backoff), cobertura dos dados, status parciais/falhas, limites de revisões, tipos de erro e ranking por branch. O relatório operacional sempre considera todos os desfechos, mesmo com `--approved-only`.

Para gerar **somente essas tabelas** a partir de uma análise antiga, sem refazer gráficos ou métricas:

```sh
uv run python -m metrics.analyze_execution \
  --analysis-dir output/analyses/20260918T175626_eabde156
```

Também aceita `--run-dir` com uma ou várias pastas de execução. Cria uma pasta nova em `output/analyses/execution_<timestamp>_<id>/`, com manifesto próprio; os dados anteriores são preservados. Não requer corpus nem dependências de gráficos. Ausências de tokens/tempos permanecem desconhecidas, e falhas propagadas do analisador são separadas de falhas próprias das branches. Veja [metrics/ANALYSIS.md](metrics/ANALYSIS.md).

### BERTScore, ROUGE-L e SARI

O módulo `metrics.semantic` usa os manifestos para comparar cada experimento com as referências humanas do corpus. O BERTScore usa XLM-R em português e cache persistente, sem chamadas a APIs de geração.

```sh
uv sync --extra metrics
uv run --extra metrics python -m metrics.semantic \
  --run-dir output/porsimplessent-runs/6eea9265-437d-4e9c-bc16-dcd0a94cbcb8
```

Produz `human_bertscore.csv` na pasta do corpus e `semantic_metrics.csv` em cada pasta de experimento. Consulte [metrics/README.md](metrics/README.md) para comparações, cache, opções de modelo e limitações de comprimento dos textos.

### NILC-Metrix

`compute_metrics.py` exige um arquivo de entrada e aceita listas JSON ou o JSONL produzido pelo workflow. Se `--output` for omitido, o resultado será salvo como `metrics.jsonl` na mesma pasta da entrada. Resultados com apenas alguns ramos válidos recebem `status: partial`, e somente as simplificações disponíveis são processadas. Documentos sem nenhuma simplificação válida recebem `status: skipped` e não interrompem a execução, mesmo com `--fail-fast`. Para computar as métricas, é necessária a instalação do pacote de métricas [NILC-Metrix](https://doi.org/10.1007/s10579-023-09693-w), disponível [neste repositório do GitHub](https://github.com/sidleal/nilcmetrix).

O argumento `--workers N` controla quantos textos são processados em paralelo (padrão: 2, mínimo: 1, sem o antigo limite de 3). Cada worker calcula as três branches de um texto sequencialmente e, ao terminar, fica disponível para outro texto sem esperar os demais. O JSONL é gravado em ordem de conclusão, não necessariamente na ordem de entrada; `item_index` mantém a identificação para `--resume`. Com `--fail-fast`, novos textos deixam de ser agendados após a detecção do erro; tarefas já iniciadas podem terminar, mas seus resultados ainda não coletados não são gravados e serão reprocessados na retomada.

Exemplo com quatro textos em paralelo:

```sh
uv run compute_metrics.py \
  --input output/runs/UUID_DA_EXECUCAO/results.jsonl \
  --nilc-metrix-folder /caminho/para/nilc-metrix \
  --workers 4
```

Consulte os argumentos disponíveis:

```sh
uv run compute_metrics.py --help
```

#### Executar com Podman

Se `docker` estiver sendo emulado pelo Podman, o `run_minimal.sh` do NILC-Metrix falha com `unknown flag: --link`. Use uma rede Podman com DNS habilitado no lugar de `--link`. Com o PostgreSQL do NILC-Metrix já provisionado e o banco restaurado, conecte o contêiner à rede (uma vez):

```sh
podman network create nilcmetrix
podman network connect --alias pgs_cohmetrix nilcmetrix pgs_cohmetrix
podman start pgs_cohmetrix
```

Se a rede ou a conexão já existirem, pule o comando correspondente. Para usar outra rede, defina `NILC_METRIX_PODMAN_NETWORK` ao executar o script. Se o PostgreSQL ainda não estiver configurado, siga a seção *Setup with Docker* do NILC-Metrix para provisionar e restaurar o banco, usando `podman` e a mesma rede. Se a imagem local `localhost/cohmetrix:noble` ainda não existir, construa-a com `podman build -t localhost/cohmetrix:noble ../nilcmetrix` depois de instalar os arquivos de ferramentas exigidos pelo NILC-Metrix.

Na raiz do SIMPLA, rode:

```sh
bash run_metrics.sh --input output/runs/UUID_DA_EXECUCAO --podman
```

Esse modo roda o mesmo `run_min.py` do NILC-Metrix, sem `--link`, e interrompe o cálculo no primeiro erro. Não é preciso apagar `metrics.jsonl`: `--resume` preserva os itens já concluídos e tenta novamente os que ficaram com `status: error`.
