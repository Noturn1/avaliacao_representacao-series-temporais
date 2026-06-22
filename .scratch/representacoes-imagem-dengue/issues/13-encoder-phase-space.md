# Codificador Phase Space Reconstruction (rasterizado)

Status: ready-for-agent

## What to build

Codificador de Reconstrução do Espaço de Fase: imerge a Sub-janela (dimensão de imersão + atraso) e rasteriza a trajetória/densidade resultante numa imagem 2D. Univariado aplicado por canal (4 canais), resolução nativa. A dimensão de imersão, o atraso e a resolução de rasterização são decididos nesta issue, com defaults documentados no módulo.

## Acceptance criteria

- [ ] `encode` retorna `[H,W,4]` na resolução escolhida; valores na faixa esperada; determinístico.
- [ ] Dimensão de imersão, atraso e resolução documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
