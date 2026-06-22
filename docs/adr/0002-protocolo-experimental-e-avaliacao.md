# Protocolo experimental e de avaliação

## Contexto

O trabalho compara 12 Representações × 4 Cabeças (CNN puro, RNN, LSTM, GRU). Afirmar que uma Representação ou Cabeça é melhor exige controlar a estocasticidade do treino e evitar vazamento temporal.

## Decisão

- **Split temporal, sem embaralhamento.** Treino nos anos iniciais, teste nos finais; validação (para *early stopping*) sai da cauda final do treino. Nunca embaralhar — séries temporais vazariam o futuro no passado.
- **Normalização ajustada só no treino.** O escalonamento [0,1] por variável é calculado com min/max do conjunto de treino e aplicado a validação/teste, evitando vazamento.
- **Transformação do alvo `log1p` fixada *a priori*** (revisado em 22/06/2026 — antes era eixo cruzado `{bruto, log1p}`). A contagem de casos de dengue é fortemente assimétrica e dominada por picos de surto, e `log1p` para dados de contagem é prática padrão; o crossing com o alvo bruto era o fator mais frágil de justificar. Treina-se em `log1p(casos)`; na avaliação inverte-se com `expm1` e todas as métricas são reportadas na **escala original**.
- **5 sementes por Célula** (revisado em 22/06/2026 — antes 10), reportando média ± desvio. Total = 48 Células × 1 alvo × 5 sementes = **240 treinos**.
- **Métricas:** MAE, RMSE e CC (Pearson), idênticas ao artigo-guia.
- **Comparação estatística:** teste de Friedman sobre o ranking das Representações, usando `(semente × Cabeça)` como blocos (5 × 4 = 20 blocos) para preservar a potência do teste mesmo com 5 sementes (dataset único); post-hoc (ex.: Nemenyi) para diferenças par-a-par.

## Consequências

- Custo de **240 treinos** (reduzido de ~960 em 22/06/2026, ao fixar `log1p` e cortar sementes de 10 para 5, para viabilizar a execução sem ferir a validade — 12 Representações, controle `CNN puro` e protocolo de split/normalização mantidos intactos); viável em GPU local dedicada — **hardware-alvo: Ryzen 5 5600X, GTX 1060 6 GB, 24 GB RAM** (desktop doméstico rodando a varredura sem parar, ~1-2 dias). A 1060 6 GB acomoda folgadamente o Backbone (2 conv 16/32) com qualquer das resoluções nativas; o gargalo é o tempo de parede, não a VRAM. Isso torna **obrigatória** a retomada após interrupção (User Story 36, `ExperimentRunner`). A base é pequena (~6,5 mil dias diários → ~6,4 mil amostras), então as Sub-janelas codificadas cabem em memória: **pré-computar e cachear os tensores `(N,5,H,W,4)` por Representação** elimina o custo de codificação por época (relevante para codificadores caros: Persistence Images/`ripser`, CWT).
- Métricas na escala original mantêm comparabilidade qualitativa com o artigo, apesar da Janela e da arquitetura serem diferentes (ver ADR-0001).
- Resultados de célula única (1 semente) servem só para prototipagem, nunca para os números finais.
