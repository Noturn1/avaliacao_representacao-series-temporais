# PRD: Comparação de Representações de Série Temporal em Imagem para Previsão de Dengue

Status: ready-for-agent

## Problem Statement

Como pesquisador de Iniciação Científica, preciso descobrir **qual forma de codificar uma série temporal em imagem** melhor alimenta arquiteturas híbridas CNN + recorrente na previsão do número de casos de dengue em Cascavel-PR. O artigo-guia (Brun) mostrou que uma CNN alimentada por gráfico de linha teve o **pior** desempenho de todos os modelos (RMSE 108,1 / CC 0,436), e o próprio autor aponta que a *forma de representação* foi a provável causa. Não se sabe qual entre as muitas codificações possíveis (GASF, GADF, RP, MTF, STFT, CWT, etc.) recupera ou supera o sinal, nem como elas interagem com cabeças recorrentes (RNN/LSTM/GRU).

## Solution

Construir uma bancada experimental que mantém a **geometria de entrada idêntica** para todas as representações e varia apenas (a) a **Representação** (12 codificações) e (b) a **Cabeça** do modelo (CNN puro, RNN, LSTM, GRU), avaliando cada combinação sob alvo bruto e `log1p`, com repetições e comparação estatística. O resultado é uma tabela e um ranking estatisticamente fundamentado de qual Representação × Cabeça melhor prevê casos de dengue.

## User Stories

1. Como pesquisador, quero carregar a série diária de Cascavel a partir de um CSV, para ter os dados prontos para janelamento.
2. Como pesquisador, quero que o carregamento **valide a contiguidade diária** da série, para que uma Janela nunca cruze um vão temporal sem eu perceber.
3. Como pesquisador, quero gerar amostras a partir de uma Janela de 60 dias, para alimentar o modelo com contexto suficiente.
4. Como pesquisador, quero que cada Janela seja fatiada em **5 Sub-janelas de 20 dias com stride 10**, para formar a sequência temporal que a Cabeça recorrente irá modelar.
5. Como pesquisador, quero que cada amostra seja associada ao número de casos em `fim_da_janela + 15` (Horizonte fixo), para alinhar o alvo ao ciclo do Aedes aegypti.
6. Como pesquisador, quero normalizar cada variável em [0,1] usando **min/max só do treino**, para evitar vazamento de informação do teste.
7. Como pesquisador, quero treinar o alvo em `log1p` (fixado *a priori*) e inverter com `expm1` na avaliação, para que os picos de surto não sequestrem o gradiente.
8. Como pesquisador, quero codificar cada Sub-janela com GASF, para testar a representação de soma angular.
9. Como pesquisador, quero codificar cada Sub-janela com GADF, para testar a representação de diferença angular.
10. Como pesquisador, quero codificar cada Sub-janela com Recurrence Plot **não-limiarizado**, para preservar textura contínua com sub-janelas curtas.
11. Como pesquisador, quero codificar com Joint Recurrence Plot, para capturar recorrência conjunta entre as variáveis.
12. Como pesquisador, quero codificar com Cross-Recurrence Plot, para capturar recorrência cruzada entre pares de variáveis.
13. Como pesquisador, quero codificar com Markov Transition Field, para testar a representação de transições de estado.
14. Como pesquisador, quero codificar com STFT/Espectrograma, para testar a representação no domínio da frequência.
15. Como pesquisador, quero codificar com CWT/Escalograma, para testar a representação tempo-escala.
16. Como pesquisador, quero codificar com Persistence Images (TDA), para testar a representação topológica.
17. Como pesquisador, quero codificar com Visibility Graph → matriz de adjacência, para testar a representação em grafo.
18. Como pesquisador, quero codificar com Phase Space Reconstruction (rasterizada), para testar a representação do espaço de fase.
19. Como pesquisador, quero codificar com a série discretizada em tons de cinza, para ter uma representação visual simples de referência.
20. Como pesquisador, quero que todas as representações usem **exatamente as mesmas Sub-janelas**, para que diferenças de desempenho se devam à codificação, e não à entrada.
21. Como pesquisador, quero que cada Representação produza imagens em sua **resolução nativa**, para não distorcer sua natureza intrínseca.
22. Como pesquisador, quero um Backbone CNN **fixo** com `GlobalAveragePooling2D`, para aceitar qualquer resolução e isolar o efeito da Representação.
23. Como pesquisador, quero aplicar o Backbone a cada Sub-janela via `TimeDistributed`, para extrair um vetor de features por passo da sequência.
24. Como pesquisador, quero acoplar uma Cabeça `CNN puro` (controle, sem recorrência), para saber se a recorrência ajuda.
25. Como pesquisador, quero acoplar uma Cabeça RNN, para modelar a evolução temporal das Sub-janelas.
26. Como pesquisador, quero acoplar uma Cabeça LSTM, para modelar dependências temporais mais longas.
27. Como pesquisador, quero acoplar uma Cabeça GRU, para comparar com LSTM a um custo menor.
28. Como pesquisador, quero dividir treino/teste pela política do artigo (treino → 30/06/2022; teste 07/2022–12/2024), para garantir surtos em ambos os lados.
29. Como pesquisador, quero uma fatia de validação temporal extraída da cauda do treino, para *early stopping* sem vazamento.
30. Como pesquisador, quero rodar cada Célula com **5 sementes**, para estimar a variância e reportar média ± desvio.
31. Como pesquisador, quero usar `(semente × Cabeça)` como blocos do teste de Friedman (20 blocos), para preservar a potência da comparação das Representações com apenas 5 sementes.
32. Como pesquisador, quero medir MAE, RMSE e CC **na escala original**, para comparabilidade com o artigo.
33. Como pesquisador, quero aplicar o teste de Friedman + post-hoc sobre o ranking, para afirmar diferenças estatisticamente significativas.
34. Como pesquisador, quero persistir métricas e curvas real-vs-previsto de cada run, para análise posterior e geração de figuras.
35. Como pesquisador, quero uma tabela comparativa final das 48 Células, para identificar a melhor combinação Representação × Cabeça.
36. Como pesquisador, quero retomar a varredura de ~960 treinos após interrupção, para não perder progresso na GPU local.

## Implementation Decisions

**Geometria de entrada (ver ADR-0001).**
- Janela = 60 dias; fatiada em 5 Sub-janelas de 20 dias, stride 10.
- 1 variável por canal → imagem `[H, W, 4]`; tensor de amostra `(5, H, W, 4)`.
- Horizonte fixo de 15 dias; alvo = `Qtde_Casos` em `fim_da_janela + 15`.
- Geometria de entrada idêntica para todas as Representações; resolução **nativa**; Backbone com `GlobalAveragePooling2D`.

**Módulos.**
- **`SeriesLoader`** — `load() → série diária (4 variáveis)`; valida contiguidade; sinaliza vãos.
- **`WindowBuilder`** — `build(série, config) → (amostras (N,5,20,4), alvos (N,))`; encapsula deslocamento temporal e fatiamento.
- **`Scaler`** — `fit(treino)` / `transform(x)` por variável (min/max do treino); `transform_target`/`inverse_target` (`log1p`/`expm1`).
- **`Encoders`** — registry de 12 codificadores com interface comum `encode(subjanela[20,4]) → imagem[H,W,4]`. Univariados aplicados por canal; JRP/CRP tratados como casos multivariados. RP/JRP/CRP **não-limiarizados**. Bibliotecas sugeridas: `pyts` (GASF/GADF/RP/MTF), `scipy.signal` (STFT), `pywavelets` (CWT), `ripser`+`persim` (Persistence Images), `ts2vg`/`networkx` (Visibility Graph). Hiperparâmetros locais de cada codificador (n_bins da MTF, wavelet da CWT, dimensão de imersão/atraso do Phase Space, resolução das Persistence Images, tipo de Visibility Graph) são decididos na issue de cada codificador, com defaults documentados.
- **`ModelBuilder`** — Backbone CNN fixo (2 conv 16/32, 3×3, ReLU, maxpool, `GlobalAveragePooling2D`) via `TimeDistributed`; Cabeça selecionável: `CNN puro` (colapsa a sequência por média/pooling), `RNN`, `LSTM`, `GRU`; saída densa linear de 1 valor.
- **`ExperimentRunner`** — executa uma Célula `(Representação, Cabeça, alvo, semente)`: monta dados, treina com *early stopping*, avalia, persiste. Suporta retomada.
- **`Evaluator`** — inverte `log1p` antes de medir; calcula MAE/RMSE/CC na escala original; agrega sementes (média ± desvio); Friedman + post-hoc (ex.: Nemenyi).
- **`ResultsStore`** — persiste métricas e curvas por run; monta a tabela comparativa.

**Protocolo (ver ADR-0002).**
- Split temporal sem embaralhamento; normalização ajustada só no treino.
- Alvo `log1p` fixado *a priori* (não é mais eixo cruzado com bruto).
- Grade = 12 Representações × 4 Cabeças × 5 sementes = **240 treinos**, em GPU local (~1-2 dias).
- Friedman com blocos `(semente × Cabeça)` = 20 para a comparação das Representações; post-hoc Nemenyi.

**Framework.** TensorFlow/Keras.

## Testing Decisions

Um bom teste verifica **comportamento externo**, não detalhes de implementação: entradas conhecidas → saídas/propriedades esperadas, sem inspecionar estado interno. Como os módulos centrais são funções puras sobre arrays/números, os testes são determinísticos e rápidos.

Módulos com testes (TDD):
- **`WindowBuilder`** — número correto de amostras; shape `(N,5,20,4)`; cada amostra são 5 sub-janelas de 20 dias com stride 10; alvo igual aos casos em `fim+15`; janelas que cruzariam o fim da série são descartadas.
- **`Encoders` (×12)** — shape de saída e nº de canais (4 para univariados); faixa de valores; propriedades matemáticas: GASF simétrico, GADF antissimétrico na diagonal, RP/JRP/CRP contínuos (não binários) e simétricos quando aplicável, MTF linhas como distribuição de probabilidade, determinismo (mesma entrada → mesma imagem).
- **`Scaler`** — min/max derivados **só do treino** (uma feature de teste fora do range do treino mapeia fora de [0,1], provando ausência de vazamento); `inverse_target(transform_target(x)) == x`.
- **`Evaluator`** — MAE/RMSE/CC contra valores calculados à mão; inversão de `log1p` aplicada **antes** de medir; CC concorda com `scipy.stats.pearsonr` num caso conhecido.

Smoke tests (não-TDD): `ModelBuilder` produz modelo que aceita `(batch,5,H,W,4)` e emite `(batch,1)` para cada Cabeça; `ExperimentRunner` roda 1 época numa Célula minúscula sem erro.

Prior art: não há testes pré-existentes no repositório; estes estabelecem o padrão (pytest, arrays sintéticos pequenos).

## Out of Scope

- Reproduzir os baselines clássicos do artigo (MLP, SVM, RF, Bagging, XGBoost) e a CNN Data Based.
- Variar a arquitetura do Backbone CNN (nº de camadas, kernels, pooling) — é a "segunda demanda" do artigo, fora deste trabalho.
- Varrer tamanho de Janela, Sub-janela, stride ou Horizonte como hiperparâmetros (ficam fixos).
- Previsão multi-step ou classificação de surto.
- Coleta/obtenção da base privada completa (entra quando disponível; bancada construída contra o esquema de `data/AmostraDados.csv`).
- Deploy, API ou interface de usuário.

## Further Notes

- **Dados (resolvido 22/06/2026, confirmado com o orientador):** a base completa é diária, contígua, sem dados faltantes e **tem coluna de tempo** (a amostra `data/AmostraDados.csv` não tem). `SeriesLoader` lê a coluna de data e valida contiguidade diária como defesa em profundidade (ver "Resolved ambiguities" no `CONTEXT.md`).
- Vocabulário do domínio em `CONTEXT.md`; decisões arquiteturais em `docs/adr/0001` e `docs/adr/0002`.
- O artigo (`RBCA - Artigo Professor Associado.pdf`) é guia qualitativo, não alvo de replicação numérica direta — a Janela e a arquitetura diferem dele intencionalmente.
