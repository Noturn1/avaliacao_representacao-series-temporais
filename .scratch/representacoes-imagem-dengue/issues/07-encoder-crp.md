# Codificador Cross-Recurrence Plot (multivariado)

Status: ready-for-agent

## What to build

Codificador CRP, tratado como caso **multivariado**: captura a recorrência cruzada entre pares de variáveis. Não-limiarizado. Resolução nativa 20×20. Quais pares e como mapeá-los em canais é decidido nesta issue com default documentado. Defaults documentados no módulo.

## Acceptance criteria

- [ ] `encode(subjanela[20,4])` retorna imagem(ns) de recorrência cruzada na resolução nativa; valores contínuos (não binários); determinístico.
- [ ] Recorrência **cruzada** entre pares de variáveis.
- [ ] Pares usados, layout de canais e demais defaults documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
