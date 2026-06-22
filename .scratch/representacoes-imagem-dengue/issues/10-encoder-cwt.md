# Codificador CWT / Escalograma

Status: ready-for-agent

## What to build

Codificador CWT (escalograma), univariado aplicado por canal (4 canais), resolução nativa (nº de escalas × comprimento). Biblioteca sugerida: `pywavelets`. A wavelet-mãe e o conjunto de escalas são decididos nesta issue, com defaults documentados no módulo.

## Acceptance criteria

- [ ] `encode` retorna `[H,W,4]` na resolução nativa do escalograma; valores na faixa esperada; determinístico.
- [ ] Wavelet-mãe, escalas e demais defaults documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
