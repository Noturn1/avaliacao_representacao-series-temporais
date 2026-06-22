# Codificador Markov Transition Field (MTF)

Status: ready-for-agent

## What to build

Codificador MTF, univariado aplicado por canal (4 canais), resolução nativa. Biblioteca sugerida: `pyts`. O `n_bins` (nº de estados de quantização) é decidido nesta issue, com default documentado no módulo.

## Acceptance criteria

- [ ] `encode` retorna `[H,W,4]` na resolução nativa; determinístico.
- [ ] Propriedade matemática: cada linha da matriz de transição se comporta como uma distribuição de probabilidade.
- [ ] `n_bins` e demais defaults documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
