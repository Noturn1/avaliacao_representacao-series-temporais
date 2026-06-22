# ExperimentRunner: varredura completa da grade + retomada

Status: ready-for-agent

## What to build

Orquestração da grade experimental completa: para cada Célula registrada (Representação × Cabeça) × 5 sementes (**240 treinos** = 12 × 4 × 5), monta dados, treina com early stopping, avalia e persiste. O alvo é `log1p` fixado *a priori* (não há mais eixo cruzado com o bruto — ver ADR-0002): treina em `log1p`, `Evaluator` inverte com `expm1` **antes** de medir. Suporta **retomada após interrupção** — essencial no desktop doméstico rodando sem parar (~1-2 dias). Pré-computa e cacheia os tensores codificados **por Representação** (computados uma vez, reusados entre Cabeças/sementes) para eliminar o custo de codificação por época.

## Acceptance criteria

- [ ] Itera a grade completa: Representações registradas × 4 Cabeças × 5 sementes (= 240 treinos com as 12 Representações).
- [ ] Alvo `log1p`: treina em `log1p`, inverte com `expm1` antes das métricas (escala original).
- [ ] Retomada: interromper e reiniciar pula runs concluídas e continua — nenhuma run repetida, nenhuma perdida.
- [ ] Tensores codificados cacheados por Representação (codificados uma vez, reusados).
- [ ] Cada run persiste métricas + curva real-vs-previsto via `ResultsStore`.

## Blocked by

- `02-esqueleto-modelo-gasf-cnn-puro.md`
- `03-cabecas-recorrentes.md`
