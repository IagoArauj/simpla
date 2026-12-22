# Sensibilidade do BERTScore F1

1117 variantes, 154 documentos. Das 501 perturbações, **45 (8.98%)** não reduziram o F1: 13 empates e 32 aumentos.

F1 compara cada candidata com o original. Δ = F1 da candidata − F1 da Natural intacta (C00) do mesmo documento, sem arredondar. Não penalizada = Δ ≥ 0. Uma queda, mesmo mínima, não comprova que o modelo reconheceu o erro. C01–C03 são controles, fora do denominador.

Ordem decrescente da taxa sem penalização. Rótulos descritivos inferidos das edições; os conjuntos de documentos e os tamanhos amostrais variam por categoria.

| Categoria | n | Quedas | Empates | Aumentos | Sem penalização | Δ mediano |
|---|---:|---:|---:|---:|---:|---:|
| P02 — anos e datas | 39 | 29 | 2 | 8 | 25.64% | -0.0000835 |
| P08 — relação causal/concessiva | 12 | 9 | 0 | 3 | 25.00% | -0.0005577 |
| P06 — condição | 20 | 17 | 1 | 2 | 15.00% | -0.0030701 |
| P03 — negação | 101 | 88 | 2 | 11 | 12.87% | -0.0005109 |
| P04 — grau de certeza | 12 | 11 | 1 | 0 | 8.33% | -0.0001958 |
| P05 — entidades e locais | 69 | 64 | 1 | 4 | 7.25% | -0.0005353 |
| P01 — números e quantidades | 94 | 89 | 3 | 2 | 5.32% | -0.0001264 |
| P07 — omissão de trecho | 154 | 149 | 3 | 2 | 3.25% | -0.0112602 |

13 perturbações têm os mesmos IDs de tokens de C00 após a tokenização do BERTScore (inclui truncamento e normalização). Entre as que mudam os tokens, 32 de 488 não foram penalizadas.

As contagens são por variante, não por documento independente. Não houve validação humana da gravidade ou do efeito semântico de cada edição.
