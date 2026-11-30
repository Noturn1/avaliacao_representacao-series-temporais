# Codificador STFT / Espectrograma

Status: done

## What to build

Codificador STFT (espectrograma de magnitude), univariado aplicado por canal (4 canais), resolução nativa (definida por `nperseg`/`noverlap`). Biblioteca sugerida: `scipy.signal.stft`. `nperseg`, `noverlap` e janela são decididos nesta issue, com defaults documentados no módulo (atenção: Sub-janela curta de 20 dias).

## Acceptance criteria

- [ ] `encode` retorna `[H,W,4]` na resolução nativa do STFT; valores na faixa esperada (magnitude); determinístico.
- [ ] Parâmetros (`nperseg`, `noverlap`, janela) e demais defaults documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`

## Comments

**30/11/2026** — Implementado em `src/dengue/encoders/` com a geometria revisada com o orientador (trecho de 15 dias → `[64,64,4]`, redimensionamento bilinear), não mais 20×20 nativo. Defaults documentados no módulo; testes em `tests/test_encoders.py`. A integração ao registry de Células (issue 02) fica para quando o modelo existir.
