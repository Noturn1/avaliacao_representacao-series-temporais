# Plano de Estudos Sequenciado — Representações de Série Temporal em Imagem para Previsão de Dengue

Plano ordenado por **dependência**: cada módulo usa o anterior. O exercício de cada módulo é um protótipo do módulo real do projeto, então ao terminar o plano você já tem boa parte da intuição (e do código de rascunho) pronta.

Legenda de prioridade: 🔴 crucial · 🟡 importante · 🟢 aprofundamento.

Referências do projeto: vocabulário em `CONTEXT.md`; decisões em `docs/adr/`; o que construir em `.scratch/representacoes-imagem-dengue/PRD.md`.

---

## Módulo 0 — Ferramental científico 🔴
**Objetivo:** ficar fluente no básico que sustenta todo o resto.
**Conceitos:** `numpy` (arrays, eixos, broadcasting), `pandas` (DataFrame, leitura de CSV), `matplotlib` (plotar séries e imagens).
**Por que importa aqui:** tudo são arrays e imagens; sem isso cada linha de código vira atrito.
**Exercício:** carregar `data/AmostraDados.csv` com pandas e plotar as 4 variáveis (Precipitação, Temp, Umidade, Casos) em um gráfico.
**Checkpoint:** você consegue, sem olhar, fatiar um array `(N,4)` em uma janela `[i:i+20, :]`?

---

## Módulo 1 — Séries temporais e janelamento 🔴
**Objetivo:** entender como uma série vira amostras de ML.
**Conceitos:** série temporal, lag/atraso, janela deslizante (sliding window), Horizonte, normalização min-max, estacionariedade, autocorrelação, e — o mais importante — **vazamento temporal (data leakage)**.
**Por que importa aqui:** é a etapa `WindowBuilder`+`Scaler`, e o erro nº1 de iniciantes (normalizar com dados do teste) está exatamente aqui. Os ADRs 0001/0002 giram em torno disso.
**Exercício:** implementar à mão (só numpy) uma função que, dada a série, gera Janelas de 60 dias fatiadas em 5 Sub-janelas de 20 dias (stride 10) e o alvo em `fim+15`. Isso *é* o `WindowBuilder`.
**Checkpoint:** explicar em uma frase por que o `Scaler` ajusta min/max **só no treino**.

---

## Módulo 2 — Regressão e métricas 🔴
**Objetivo:** saber medir e interpretar previsões.
**Conceitos:** MAE vs RMSE (por que RMSE pune picos), correlação de Pearson (CC), `log1p`/`expm1` e por que ajuda alvos assimétricos.
**Por que importa aqui:** é o `Evaluator`; e a decisão de testar `log1p` (ADR-0002) só faz sentido se você entende o efeito dos picos no RMSE.
**Exercício:** num alvo sintético muito assimétrico (muitos zeros, poucos picos), calcular as 3 métricas à mão e com `sklearn`/`scipy`; comparar RMSE com e sem `log1p`. Estabelecer o baseline "prever sempre a média" e medir.
**Checkpoint:** por que um modelo que "chuta perto de zero" pode ter CC razoável e RMSE péssimo?

---

## Módulo 3 — CNN: fundamentos 🔴
**Objetivo:** entender o "olho" que lê uma imagem.
**Conceitos:** convolução, kernel, stride, padding, feature map, canais, pooling (max/avg), e **GlobalAveragePooling2D**.
**Por que importa aqui:** é o Backbone fixo. O GAP é o truque (ADR-0001) que deixa o backbone aceitar imagens de tamanhos diferentes — central para "resolução nativa".
**Exercício:** no Keras, montar uma CNN minúscula que recebe `(H,W,4)` e devolve 1 número; passar uma imagem aleatória e conferir os shapes em cada camada.
**Checkpoint:** por que com GAP no fim a CNN aceita 20×20 e 35×35 sem mudar a arquitetura?

---

## Módulo 4 — Primeira representação (ver antes de teorizar) 🔴🟢
**Objetivo:** conectar teoria → imagem com as mãos.
**Conceitos:** discretização/binning (série em cinza); primeiro contato com GASF, GADF, RP, MTF via `pyts`.
**Por que importa aqui:** desmistifica "série vira imagem". Ver as imagens lado a lado dá mais intuição que páginas de teoria.
**Exercício:** pegar UMA Sub-janela de 20 dias da amostra e gerar: (a) imagem em cinza por binning, (b) GASF, (c) GADF, (d) RP não-limiarizado, (e) MTF — usando `pyts` — e plotar as 5 lado a lado.
**Checkpoint:** descrever em uma frase o que cada uma das 5 imagens "mostra" da série.

---

## Módulo 5 — Redes recorrentes 🔴
**Objetivo:** entender a "memória" que liga as 5 imagens em ordem.
**Conceitos:** RNN simples → problema do gradiente que desaparece → **LSTM** (portões/gates) → **GRU** (versão enxuta). Estado oculto, sequência.
**Por que importa aqui:** são 3 das 4 Cabeças. Interpretar resultados exige saber *por que* cada uma existe.
**Exercício:** treinar uma LSTM simples para prever o próximo valor de uma senoide ruidosa; trocar por GRU e comparar.
**Checkpoint:** LSTM vs GRU em uma frase; por que ambas batem a RNN simples em sequências longas.

---

## Módulo 6 — A ponte híbrida CNN+RNN (o coração) 🔴
**Objetivo:** juntar olho + memória.
**Conceitos:** `TimeDistributed` (aplicar a mesma CNN a cada item de uma sequência), como o vetor de features da CNN vira entrada da recorrente.
**Por que importa aqui:** é o `ModelBuilder` e a decisão pivotal (ADR-0001). Sem entender isso, o projeto inteiro fica opaco.
**Exercício:** montar `entrada (5,H,W,4) → TimeDistributed(CNN) → LSTM → Dense(1)`; passar um lote sintético e traçar os shapes camada a camada; trocar a Cabeça por GRU, RNN e por "CNN puro" (média da sequência).
**Checkpoint:** desenhar (no papel) o caminho de um tensor `(batch,5,20,20,4)` até `(batch,1)`.

---

## Módulo 7 — Famílias de representação a fundo 🟡🟢
Estude na ordem abaixo (melhor retorno primeiro). Em cada sub-tópico, repita o exercício: codificar a MESMA Sub-janela e comparar a imagem com as do Módulo 4.

- **7a. Espaço de fase / imersão por atraso (Takens) 🟢** — destrava RP, JRP, CRP, Phase Space e Persistence de uma vez. Conceitos: atrator, dimensão de imersão, atraso τ.
- **7b. Tempo-frequência 🟡** — Fourier → STFT (espectrograma) → wavelets/CWT (escalograma). Quando usar cada um (estacionário vs não-estacionário).
- **7c. Gram angular e Markov 🟡** — leitura-base: **Wang & Oates (2015), "Encoding Time Series as Images"** (origem de GASF/GADF/MTF e da `pyts`).
- **7d. TDA e Visibility Graphs 🟢** — homologia persistente → Persistence Images; grafo de visibilidade → matriz de adjacência. Mais de nicho; estude ao chegar nessas issues.

**Checkpoint do módulo:** para cada uma das 12 representações, dizer em uma frase o que a imagem codifica.

---

## Módulo 8 — Protocolo experimental e estatística 🟡
**Objetivo:** transformar "achei melhor" em "é melhor com significância".
**Conceitos:** split temporal, early stopping, validação sem vazamento, múltiplas sementes, média±desvio, **teste de Friedman + post-hoc (Nemenyi)**.
**Por que importa aqui:** é o `ExperimentRunner`+`Evaluator` e o ADR-0002. É o que dá credibilidade ao ranking final.
**Exercício:** rodar 1 Célula minúscula com 3 sementes e reportar média±desvio; aplicar o teste de Friedman a uma tabela fictícia de resultados de 12 representações.
**Checkpoint:** por que reportar 1 semente é cientificamente fraco?

---

## Módulo 9 — Releitura crítica do artigo 🟡
**Objetivo:** fechar o ciclo.
**Atividade:** reler `RBCA - Artigo Professor Associado.pdf` agora que você entende cada peça; anotar exatamente o que o seu trabalho muda em relação a ele (Janela, arquitetura híbrida, 12 representações) e por quê.
**Checkpoint:** explicar, para uma banca, por que a CNN sobre gráfico de linha foi a pior do artigo e como suas representações atacam esse problema.

---

## Mapa: módulo de estudo → módulo do projeto

| Estudo | Vira / prepara |
|---|---|
| 1 | `WindowBuilder` |
| 1, 2 | `Scaler`, `Evaluator` |
| 3, 6 | `ModelBuilder` (Backbone + Cabeça) |
| 4, 7 | `Encoders` (×12) |
| 8 | `ExperimentRunner`, comparação estatística |

Ao terminar o Módulo 6 você já consegue acompanhar/implementar a **issue tracer-bullet `03`** (pipeline ponta a ponta com 1 encoder simples). Os Módulos 7–8 acompanham as issues de encoder e de avaliação.
