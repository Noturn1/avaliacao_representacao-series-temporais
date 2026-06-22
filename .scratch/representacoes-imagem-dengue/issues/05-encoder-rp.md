# Codificador Recurrence Plot (não-limiarizado)

Status: ready-for-agent

## What to build

Codificador RP **não-limiarizado** (preserva textura contínua, importante com Sub-janelas curtas de 20 dias), univariado aplicado por canal (4 canais), resolução nativa 20×20. Biblioteca sugerida: `pyts` (`RecurrencePlot` sem limiar). Defaults documentados no módulo.

## Acceptance criteria

- [ ] `encode` retorna `[20,20,4]`; valores contínuos (não binários); determinístico.
- [ ] Propriedade matemática: matriz simétrica.
- [ ] Registrado no registry e utilizável como qualquer Célula.
- [ ] Confirmado que NÃO é limiarizado (saída contínua).

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
