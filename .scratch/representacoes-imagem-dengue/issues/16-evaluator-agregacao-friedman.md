# Evaluator: agregação de sementes + Friedman + post-hoc Nemenyi

Status: ready-for-agent

## What to build

Agregação estatística sobre os resultados persistidos: por Célula, média ± desvio das métricas (MAE/RMSE/CC na escala original) sobre as 5 sementes; teste de **Friedman** sobre o ranking das 12 Representações, usando `(semente × Cabeça)` como blocos (5 × 4 = 20 blocos) para preservar a potência do teste com dataset único; post-hoc **Nemenyi** para diferenças par-a-par. Permite afirmar que uma Representação é significativamente melhor.

## Acceptance criteria

- [ ] Agregação por Célula: média ± desvio entre as 5 sementes.
- [ ] Teste de Friedman sobre o ranking das Representações, com `(semente × Cabeça)` = 20 blocos; reporta estatística + p-valor.
- [ ] Post-hoc Nemenyi produz significância par-a-par.
- [ ] Verificado contra um caso conhecido pequeno (Friedman concorda com `scipy`; ranking coerente).

## Blocked by

- `15-experiment-runner-varredura.md`
