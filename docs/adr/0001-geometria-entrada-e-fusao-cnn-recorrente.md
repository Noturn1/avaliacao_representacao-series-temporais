# Geometria de entrada e fusão CNN–recorrente

## Contexto

O artigo-guia (Brun) usa uma Janela de 8 dias codificada como uma única imagem de gráfico de linha, alimentando uma CNN simples. Nosso trabalho estuda **representações de série temporal em imagem** combinadas com arquiteturas **híbridas CNN + recorrente (RNN/LSTM/GRU)**. Uma Janela de 8 dias produz imagens 8×8 nas representações do tipo `L×L` (GASF, GADF, RP, MTF, JRP, CRP), pequenas demais para a CNN, e não oferece nenhuma sequência temporal real para a camada recorrente modelar.

## Decisão

1. **Janela de 60 dias** (desacoplada dos 8 dias do artigo), capturando ~2 ciclos mensais e gerando imagens com textura suficiente.
2. **Fusão `TimeDistributed(CNN) → recorrente`** (Opção B): a Janela é fatiada numa sequência de **5 Sub-janelas** de 20 dias com stride de 10 (50% de sobreposição). Cada Sub-janela é codificada numa imagem `20×20×4` (uma variável por canal). A CNN, aplicada via `TimeDistributed`, extrai um vetor de features por Sub-janela, e a camada recorrente modela a evolução temporal ao longo das 5 Sub-janelas.

Tensor de entrada por amostra: `(5, 20, 20, 4)` para as representações `L×L`. Saída: 1 valor (regressão da contagem de casos em `fim_da_janela + 15`).

3. **Geometria de entrada idêntica para todas as Representações; resolução nativa.** Todas as Representações recebem exatamente as mesmas 5 Sub-janelas de 20 dias × 4 variáveis. Cada Representação produz imagens em sua **resolução nativa** (20×20 para as `L×L`; arbitrária para STFT/CWT/Persistence/Phase Space), e o Backbone usa `GlobalAveragePooling2D` para aceitar qualquer dimensão espacial sem redimensionar. A pergunta científica é, portanto: "dada a mesma entrada, qual codificação extrai mais estrutura preditiva?".

## Consequências

- **Por que não a Opção A (imagem única + reshape):** a "sequência" lida pela recorrente seria espacial, não temporal, tornando a camada recorrente decorativa — o que esvaziaria o eixo central de estudo (CNN puro vs. CNN+RNN/LSTM/GRU).
- O baseline do artigo deixa de ser diretamente comparável em números absolutos; serve apenas como referência qualitativa.
- Janela, tamanho de Sub-janela e stride ficam fixos (não são varridos) para manter a grade experimental tratável; representação e arquitetura são os únicos eixos.
