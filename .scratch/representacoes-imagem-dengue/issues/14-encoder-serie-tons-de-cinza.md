# Codificador série discretizada em tons de cinza

Status: ready-for-agent

## What to build

Codificador de referência simples: discretiza a Sub-janela em uma imagem em tons de cinza, univariado aplicado por canal (4 canais), resolução nativa. Serve como linha de base visual contra as representações mais elaboradas. O esquema de discretização (nº de níveis, layout) é decidido nesta issue, com default documentado no módulo.

## Acceptance criteria

- [ ] `encode` retorna `[H,W,4]` na resolução nativa; valores na faixa de tons de cinza esperada; determinístico.
- [ ] Esquema de discretização documentado no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
