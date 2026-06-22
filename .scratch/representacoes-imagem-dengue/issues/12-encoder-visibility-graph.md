# Codificador Visibility Graph → matriz de adjacência

Status: ready-for-agent

## What to build

Codificador de Gráfico de Visibilidade: constrói o grafo de visibilidade da Sub-janela e o exporta como matriz de adjacência (20×20). Univariado aplicado por canal (4 canais), resolução nativa. Bibliotecas sugeridas: `ts2vg` / `networkx`. O tipo (visibilidade natural vs. horizontal) é decidido nesta issue, com default documentado no módulo.

## Acceptance criteria

- [ ] `encode` retorna a matriz de adjacência `[20,20,4]`; determinístico.
- [ ] Matriz de adjacência simétrica; valores na faixa esperada.
- [ ] Tipo de visibilidade e demais defaults documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
