# Pipeline de dados: SeriesLoader + WindowBuilder + Scaler

Status: ready-for-agent

## Parent

`.scratch/representacoes-imagem-dengue/PRD.md`

## What to build

A base do pipeline que transforma o CSV diário de Cascavel nos tensores de amostra prontos para codificação, sem vazamento temporal. Três módulos puros (TDD):

- **`SeriesLoader`** — `load()` lê o CSV diário (4 variáveis: `Precipitacao`, `Temp_media`, `Umidade_rel`, `Qtde_Casos`), usando a **coluna de data** da base completa. Valida que dias consecutivos diferem por exatamente 1 dia e **falha alto** num vão (não silenciosamente). Ver "Resolved ambiguities" no `CONTEXT.md`.
- **`WindowBuilder`** — `build(série, config) → (amostras (N,5,20,4), alvos (N,))`. Janela de 60 dias fatiada em 5 Sub-janelas de 20 dias com stride 10; alvo = `Qtde_Casos` em `fim_da_janela + 15` (Horizonte). Janelas que cruzariam o fim da série são descartadas.
- **`Scaler`** — `fit(treino)` deriva min/max **só do treino** por variável; `transform(x)` mapeia para [0,1]. `transform_target`/`inverse_target` via `log1p`/`expm1` (usado como eixo da grade mais adiante).

## Acceptance criteria

- [ ] `SeriesLoader` lê a coluna de data; valida contiguidade diária; uma lacuna sintética levanta erro em vez de passar silenciosamente.
- [ ] Retorna a série diária com as 4 variáveis na ordem esperada.
- [ ] `WindowBuilder` produz o número correto de amostras e shape `(N,5,20,4)`; cada amostra são 5 Sub-janelas de 20 dias com stride 10.
- [ ] Alvo de cada amostra igual a `Qtde_Casos` em `fim+15`; janelas que cruzariam o fim da série são descartadas.
- [ ] `Scaler`: min/max derivados só do treino — uma feature de teste fora do range do treino mapeia fora de [0,1] (prova ausência de vazamento).
- [ ] `inverse_target(transform_target(x)) == x`.
- [ ] Testes em pytest, determinísticos, com arrays sintéticos pequenos.

## Blocked by

None - can start immediately.

## Comments

**22/06/2026 — implementado (TDD).** Todos os critérios de aceite cobertos por 9 testes (`venv/bin/python -m pytest`, 9 passed).
- `src/dengue/data/series_loader.py` — `load()` + `SeriesGapError` + `VARIAVEIS`. Testes: `tests/test_series_loader.py`.
- `src/dengue/data/window_builder.py` — `build()` + `WindowConfig`. Testes: `tests/test_window_builder.py`.
- `src/dengue/data/scaler.py` — `Scaler` (`fit`/`transform`/`transform_target`/`inverse_target`). Testes: `tests/test_scaler.py`.
- Scaffolding do projeto criado: `pyproject.toml` (pacote `dengue` em `src/`, pytest com `pythonpath=src`); deps `numpy`/`pandas`/`pytest` no venv.
- **Convenção do alvo fixada:** índice do alvo = `início + (janela-1) + horizonte` (= último dia da Janela + 15 dias). Encodada em `WindowConfig` e nos testes.
- **Pendência herdada:** `date_column` default `"Data"` — confirmar o nome real da coluna de data quando a base completa chegar (a amostra `data/AmostraDados.csv` não tem essa coluna).
