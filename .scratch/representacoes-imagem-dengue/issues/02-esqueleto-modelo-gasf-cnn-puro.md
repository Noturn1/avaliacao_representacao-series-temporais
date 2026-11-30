# Esqueleto de modelo ponta-a-ponta: GASF + Backbone + Cabeça CNN puro

Status: ready-for-agent

## What to build

O esqueleto andante que fecha o pipeline ponta-a-ponta para uma única Célula `(GASF, CNN puro, alvo bruto, 1 semente)`, provando que dados → codificação → modelo → treino → avaliação → persistência fluem. Estabelece as interfaces que as fatias seguintes estendem.

- **`Encoders`** — registry com interface comum `encode(subjanela[20,4]) → imagem[H,W,4]`. Primeiro codificador: **GASF** (univariado, aplicado por canal → 4 canais, resolução nativa 20×20; `pyts`).
- **`ModelBuilder`** — Backbone CNN **fixo** (2 conv 16/32, 3×3, ReLU, maxpool, `GlobalAveragePooling2D`) aplicado via `TimeDistributed`; Cabeça `CNN puro` (colapsa a sequência de 5 vetores por média/pooling); saída densa linear de 1 valor. O `GlobalAveragePooling2D` aceita qualquer resolução nativa.
- **`ExperimentRunner`** (mínimo) — roda 1 Célula: monta dados (fatia 01), treina com early stopping numa cauda temporal de validação, avalia, persiste.
- **`Evaluator`** (core) — MAE/RMSE/CC na **escala original**; inverte o alvo genericamente via `inverse_target` antes de medir.
- **`ResultsStore`** (core) — persiste métricas e a curva real-vs-previsto por run.

## Acceptance criteria

- [ ] Registry expõe GASF pela interface comum; `encode` retorna `[20,20,4]`; GASF é simétrico; valores na faixa esperada; determinístico (mesma entrada → mesma imagem).
- [ ] Backbone aceita `(batch,5,H,W,4)`, via `TimeDistributed` emite um vetor de features por Sub-janela; funciona com qualquer `H,W` (graças ao `GlobalAveragePooling2D`).
- [ ] Cabeça `CNN puro` produz saída `(batch,1)` (smoke test).
- [ ] Uma Célula treina ponta-a-ponta com early stopping e produz MAE/RMSE/CC.
- [ ] `Evaluator`: métricas conferem com valores calculados à mão; CC concorda com `scipy.stats.pearsonr` num caso conhecido; inversão do alvo aplicada **antes** de medir.
- [ ] `ResultsStore` persiste métricas + curva real-vs-previsto.

## Blocked by

- `01-pipeline-de-dados.md`

## Comments

**30/11/2026** — O Codificador GASF já existe (`src/dengue/encoders/gramian.py`, trecho 15 dias → `[64,64,4]`, sem reescala por trecho para preservar amplitude). Esta issue fica com Backbone, Cabeça CNN puro, treino e persistência; a geometria da amostra (sub-janelas ou não) precisa ser fechada antes — ver CONTEXT.md, "Resolved ambiguities".
