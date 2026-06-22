# Cabeças recorrentes: RNN, LSTM, GRU

Status: ready-for-agent

## What to build

Adicionar as três Cabeças recorrentes ao `ModelBuilder`, selecionáveis por nome, mantendo o Backbone idêntico. A camada recorrente modela a evolução temporal ao longo das 5 Sub-janelas. Com isso, a mesma Célula GASF passa a rodar nas 4 Cabeças (`CNN puro`, `RNN`, `LSTM`, `GRU`).

## Acceptance criteria

- [ ] `ModelBuilder` constrói cada Cabeça `RNN`/`LSTM`/`GRU`; cada uma aceita `(batch,5,H,W,4)` e emite `(batch,1)` (smoke test).
- [ ] A Cabeça é selecionável por nome; o Backbone é o mesmo em todas as Cabeças.
- [ ] `ExperimentRunner` roda uma Célula com qualquer das 4 Cabeças.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
