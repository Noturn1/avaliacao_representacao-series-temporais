# Codificador GADF (Gramian Angular Difference Field)

Status: ready-for-agent

## What to build

Codificador GADF registrado na interface comum `encode(subjanela[20,4]) → imagem[20,20,4]`, univariado aplicado por canal (4 canais), resolução nativa. Biblioteca sugerida: `pyts`. Hiperparâmetros locais decididos aqui, com defaults documentados no próprio módulo.

## Acceptance criteria

- [ ] `encode` retorna `[20,20,4]`; valores na faixa esperada; determinístico.
- [ ] Propriedade matemática: GADF antissimétrico na diagonal.
- [ ] Registrado no registry e utilizável pelo `ExperimentRunner` como qualquer Célula.
- [ ] Defaults dos hiperparâmetros documentados no módulo.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
