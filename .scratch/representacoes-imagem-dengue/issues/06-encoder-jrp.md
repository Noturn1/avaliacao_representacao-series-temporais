# Codificador Joint Recurrence Plot (multivariado)

Status: ready-for-agent

## What to build

Codificador JRP, tratado como caso **multivariado**: captura a recorrência conjunta entre as 4 variáveis (tipicamente o produto de Hadamard dos RPs individuais). Não-limiarizado. Resolução nativa 20×20. O layout de canais da saída é decidido nesta issue com default documentado (o Backbone aceita qualquer nº de canais, pois cada Representação constrói seu próprio Backbone). Defaults documentados no módulo.

## Acceptance criteria

- [ ] `encode(subjanela[20,4])` retorna imagem de recorrência conjunta na resolução nativa; valores contínuos (não binários); determinístico.
- [ ] Recorrência **conjunta** entre as variáveis (não por canal independente).
- [ ] Layout de canais e demais defaults documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
