"""Representações tempo-frequência: STFT (espectrograma) e CWT (escalograma).

Ambas respondem "quais ritmos de oscilação existem e quando", mas fatiam o
problema de jeitos diferentes. Com só 15 amostras, os defaults abaixo são
escolhas conscientes e devem ser revistos se a geometria mudar.

STFT (`scipy.signal.stft`)
    Desliza uma janela Hann de `NPERSEG = 8` dias com passo 1
    (`noverlap = 7`) e tira a FFT de cada trecho → magnitude `|Z|`.
    Sem padding nas bordas (`boundary=None`, `padded=False`) para não inventar
    dias: matriz nativa 5 frequências × 8 instantes. Resolução fixa: períodos de
    2 a 8 dias + o nível médio (bin 0, que preserva a magnitude dos casos).

CWT (`pywt.cwt`, wavelet Morlet)
    Correlaciona a série com versões esticadas da wavelet, escalas 1..15 →
    magnitude `|W|`, matriz nativa 15 escalas × 15 dias. Resolução adaptativa:
    escalas pequenas localizam bem eventos rápidos, grandes captam tendências.
    A Morlet tem média ~zero, então o CWT descreve **variação**, não o nível
    absoluto; nas bordas (primeiros e últimos dias) há efeito de borda.
"""

import numpy as np
import pywt
from scipy.signal import stft as _scipy_stft

from ._base import por_canal

NPERSEG = 8
NOVERLAP = 7
JANELA_STFT = "hann"

WAVELET = "morl"
ESCALAS_MAX = 15


def stft_1d(x):
    _, _, z = _scipy_stft(
        np.asarray(x, dtype=float),
        fs=1.0,
        window=JANELA_STFT,
        nperseg=NPERSEG,
        noverlap=NOVERLAP,
        detrend=False,
        boundary=None,
        padded=False,
    )
    return np.abs(z)


def cwt_1d(x):
    escalas = np.arange(1, ESCALAS_MAX + 1)
    coeficientes, _ = pywt.cwt(np.asarray(x, dtype=float), escalas, WAVELET)
    return np.abs(coeficientes)


def stft(trecho):
    return por_canal(stft_1d, trecho)


def cwt(trecho):
    return por_canal(cwt_1d, trecho)
