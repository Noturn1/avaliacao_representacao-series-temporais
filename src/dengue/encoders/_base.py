"""Peças comuns a todos os Codificadores.

Contrato (decidido com o orientador, 30/11/2026): cada Codificador recebe um
trecho de 15 dias × N variáveis, já escalonado em [0,1] pelo `Scaler` (min/max só
do treino), e devolve uma imagem `64×64×N` — **uma variável por canal**. Cada
Representação produz primeiro sua matriz nativa (ex.: 15×15 nas Gramian, 5×8 no
STFT) e ela é redimensionada para 64×64 por interpolação bilinear, para que o
Backbone receba sempre a mesma geometria.
"""

import numpy as np
from scipy.ndimage import zoom

TAMANHO_IMAGEM = 64


def redimensionar(matriz, tamanho=TAMANHO_IMAGEM):
    """Interpola bilinearmente uma matriz 2-D qualquer para `tamanho × tamanho`."""
    matriz = np.asarray(matriz, dtype=float)
    fatores = (tamanho / matriz.shape[0], tamanho / matriz.shape[1])
    saida = zoom(matriz, fatores, order=1, mode="nearest")
    assert saida.shape == (tamanho, tamanho), saida.shape
    return saida


def por_canal(codificador_1d, trecho, tamanho=TAMANHO_IMAGEM):
    """Aplica um codificador univariado a cada variável e empilha como canais.

    `trecho` tem formato `[dias, variáveis]`; a saída, `[tamanho, tamanho, variáveis]`.
    """
    trecho = np.asarray(trecho, dtype=float)
    if trecho.ndim != 2:
        raise ValueError(
            f"Trecho deve ter formato [dias, variáveis]; recebido shape {trecho.shape}."
        )
    canais = [redimensionar(codificador_1d(trecho[:, v]), tamanho) for v in range(trecho.shape[1])]
    return np.stack(canais, axis=-1)
