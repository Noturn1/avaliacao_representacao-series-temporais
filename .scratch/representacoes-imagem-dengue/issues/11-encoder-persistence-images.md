# Codificador Persistence Images (TDA)

Status: ready-for-agent

## What to build

Codificador de Persistence Images (Análise Topológica de Dados): da Sub-janela deriva um diagrama de persistência e o rasteriza numa imagem. Univariado aplicado por canal (4 canais), resolução nativa. Bibliotecas sugeridas: `ripser` + `persim`. A imersão (dimensão/atraso) para gerar a nuvem de pontos, a resolução da imagem e a função de peso/variância são decididas nesta issue, com defaults documentados no módulo.

## Acceptance criteria

- [ ] `encode` retorna `[H,W,4]` na resolução escolhida; valores na faixa esperada; determinístico.
- [ ] Imersão, resolução e parâmetros da persistence image documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
