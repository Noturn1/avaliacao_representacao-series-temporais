# Previsão de Dengue por Representação de Série Temporal em Imagem

Trabalho de Iniciação Científica que avalia diferentes formas de **codificar** uma série temporal em imagem como entrada para arquiteturas híbridas (CNN combinada com redes recorrentes), aplicado à previsão do número de casos de dengue em Cascavel-PR. O artigo do Prof. Brun serve como guia, não como alvo de replicação.

## Language

**Janela**:
Recorte contíguo de dias consecutivos da série que forma o contexto de uma única amostra de entrada. Tem 60 dias.
_Avoid_: lote, batch, segmento

**Horizonte**:
Distância em dias entre o fim da Janela e o dia cujo número de casos é o alvo. Fixado em 15 dias.
_Avoid_: lag, atraso

**Deslocamento temporal**:
O ato de associar uma Janela ao alvo situado `Horizonte` dias à frente do seu fim.
_Avoid_: shift, offset

**Caso**:
Uma ocorrência diária confirmada de dengue. A contagem diária (`Qtde_Casos`) é tanto uma variável de entrada quanto a variável-alvo da previsão.
_Avoid_: ocorrência, registro

**Sub-janela**:
Recorte de 20 dias dentro de uma Janela, avançando de 10 em 10 dias (50% de sobreposição), gerando 5 sub-janelas por Janela. Cada Sub-janela é codificada em uma imagem; a sequência das 5 imagens é a entrada da parte recorrente.
_Avoid_: frame, passo, time-step

**Representação**:
Uma forma específica de codificar a série temporal de uma Janela em imagem (GASF, GADF, RP, MTF, STFT, etc.). É o objeto central de comparação do trabalho.
_Avoid_: encoding, transformação, feature

**Codificador**:
A função que transforma uma Janela na imagem de uma dada Representação.
_Avoid_: encoder, transformador

**Backbone**:
A parte CNN extratora de features, aplicada via `TimeDistributed` a cada Sub-janela. É idêntica em todos os experimentos — só a Cabeça varia.
_Avoid_: extrator, base

**Cabeça**:
A parte do modelo após o Backbone que colapsa a sequência de 5 vetores de features em uma previsão. Uma das quatro: `CNN puro` (controle, sem recorrência), `RNN`, `LSTM`, `GRU`.
_Avoid_: head, topo

**Célula**:
Um par (Representação, Cabeça) — um único experimento da grade. A grade tem 12 × 4 = 48 Células.
_Avoid_: experimento, run

## Relationships

- Uma **Janela** é associada a exatamente um alvo, via **Deslocamento temporal** de um **Horizonte** de 15 dias.
- Um **Codificador** transforma uma **Janela** em uma imagem de uma **Representação**.
- A previsão é uma regressão: dada uma **Janela**, estima-se a contagem de **Caso**s no dia `fim_da_janela + Horizonte`.

## Resolved ambiguities

- **Geometria das imagens e ordem das Representações** (decidido com o orientador; registrado em 30/11/2026): cada imagem codifica um trecho de **15 dias** e é entregue em **64×64** (matriz nativa da Representação redimensionada por interpolação bilinear), uma variável por canal → `[64, 64, 4]`. Isso **revisa parcialmente o ADR-0001** (60 dias / Sub-janelas de 20 / resolução nativa). A primeira leva de Codificadores é **STFT, CWT, GASF e GADF** (`src/dengue/encoders/`); as demais Representações serão definidas em sessões futuras com o orientador. **Ainda em aberto:** como os trechos de 15 dias se organizam numa amostra (Janela única ou sequência para a Cabeça recorrente) — até lá o `WindowBuilder` segue com a geometria antiga.

- **Contiguidade da série** (revisado em 30/11/2026 — o registro de 22/06 dizia que a base teria coluna de data, o que não se confirmou): a base completa (`data/Dados 2007-2024.csv`) é **diária e contígua, mas não tem coluna de data**. Cada linha é um dia, em ordem, a partir de 01/01/2007 (6.575 linhas = 01/01/2007 a 31/12/2024). O `SeriesLoader` reconstrói o índice diário a partir dessa data de início e, como a contiguidade não pode ser verificada, a defesa em profundidade passa a ser nos valores: célula vazia ou não numérica falha alto, não silenciosamente.
