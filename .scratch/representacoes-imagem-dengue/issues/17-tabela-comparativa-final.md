# Tabela comparativa final (48 Células)

Status: ready-for-agent

## What to build

Consolidar o `ResultsStore` numa tabela comparativa final das 48 Células (12 Representações × 4 Cabeças, alvo `log1p`), com as métricas agregadas (média ± desvio, escala original) e o ranking, identificando a melhor combinação Representação × Cabeça. É o entregável final do trabalho.

## Acceptance criteria

- [ ] Tabela lista as 48 Células com média ± desvio de MAE/RMSE/CC (escala original).
- [ ] Coluna de ranking; melhor combinação Representação × Cabeça identificável.
- [ ] Gerada a partir dos resultados persistidos; reproduzível a partir do `ResultsStore`.

## Blocked by

- `15-experiment-runner-varredura.md`
- `16-evaluator-agregacao-friedman.md`
