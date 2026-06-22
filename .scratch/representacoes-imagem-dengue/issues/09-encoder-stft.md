# Codificador STFT / Espectrograma

Status: ready-for-agent

## What to build

Codificador STFT (espectrograma de magnitude), univariado aplicado por canal (4 canais), resolução nativa (definida por `nperseg`/`noverlap`). Biblioteca sugerida: `scipy.signal.stft`. `nperseg`, `noverlap` e janela são decididos nesta issue, com defaults documentados no módulo (atenção: Sub-janela curta de 20 dias).

## Acceptance criteria

- [ ] `encode` retorna `[H,W,4]` na resolução nativa do STFT; valores na faixa esperada (magnitude); determinístico.
- [ ] Parâmetros (`nperseg`, `noverlap`, janela) e demais defaults documentados no módulo.
- [ ] Registrado no registry e utilizável como qualquer Célula.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
