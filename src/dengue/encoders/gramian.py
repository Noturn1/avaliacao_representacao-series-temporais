"""Gramian Angular Fields: GASF (soma) e GADF (diferença).

Passo a passo para uma variável `x` de 15 dias:

1. Levar `x` de [0,1] para [-1,1]: `x̃ = 2x − 1`.
2. Interpretar cada valor como um ângulo: `φ = arccos(x̃)` ∈ [0, π].
3. Montar a matriz 15×15 comparando todos os pares de dias (i, j):
   - GASF: `cos(φᵢ + φⱼ)` — simétrica; a diagonal `cos(2φᵢ)` guarda o próprio valor.
   - GADF: `sin(φᵢ − φⱼ)` — antissimétrica; diagonal nula.

**Decisão: sem reescala por trecho.** Bibliotecas como `pyts` reescalam cada
trecho para o próprio min/max. Isso apagaria a magnitude: 15 dias com 0–1 caso e
15 dias com 0–300 casos virariam a mesma imagem. Aqui usamos o escalonamento
global do `Scaler` (min/max do treino), que preserva a amplitude. Valores fora de
[0,1] (no teste, um surto maior que o máximo do treino) saturam nas bordas.

Implementado com identidades trigonométricas, sem `arccos` explícito:
`cos(a+b) = cos a cos b − sin a sin b` e `sin(a−b) = sin a cos b − cos a sin b`,
com `cos φ = x̃` e `sin φ = √(1 − x̃²)`.
"""

import numpy as np

from ._base import por_canal


def _cos_sin(x):
    x_til = np.clip(2 * np.asarray(x, dtype=float) - 1, -1.0, 1.0)
    return x_til, np.sqrt(1.0 - x_til**2)


def gasf_1d(x):
    cos, sin = _cos_sin(x)
    return np.outer(cos, cos) - np.outer(sin, sin)


def gadf_1d(x):
    cos, sin = _cos_sin(x)
    return np.outer(sin, cos) - np.outer(cos, sin)


def gasf(trecho):
    return por_canal(gasf_1d, trecho)


def gadf(trecho):
    return por_canal(gadf_1d, trecho)
