# Codificador GADF (Gramian Angular Difference Field)

Status: done

## What to build

Codificador GADF registrado na interface comum `encode(subjanela[20,4]) → imagem[20,20,4]`, univariado aplicado por canal (4 canais), resolução nativa. Biblioteca sugerida: `pyts`. Hiperparâmetros locais decididos aqui, com defaults documentados no próprio módulo.

## Acceptance criteria

- [ ] `encode` retorna `[20,20,4]`; valores na faixa esperada; determinístico.
- [ ] Propriedade matemática: GADF antissimétrico na diagonal.
- [ ] Registrado no registry e utilizável pelo `ExperimentRunner` como qualquer Célula.
- [ ] Defaults dos hiperparâmetros documentados no módulo.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`

## Comments

**30/11/2026** — Implementado em `src/dengue/encoders/` com a geometria revisada com o orientador (trecho de 15 dias → `[64,64,4]`, redimensionamento bilinear), não mais 20×20 nativo. Defaults documentados no módulo; testes em `tests/test_encoders.py`. A integração ao registry de Células (issue 02) fica para quando o modelo existir.
