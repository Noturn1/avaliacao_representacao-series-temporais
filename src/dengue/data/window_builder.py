"""Gera amostras a partir de Janelas da série diária.

Uma Janela de 60 dias é fatiada em 5 Sub-janelas de 20 dias com stride 10
(50% de sobreposição). O alvo é a contagem de Casos a `Horizonte` dias do fim
da Janela. Janelas cujo alvo cairia além do fim da série são descartadas.
Ver CONTEXT.md (Janela, Sub-janela, Horizonte, Deslocamento temporal) e ADR-0001.
"""

from dataclasses import dataclass

import numpy as np

from .series_loader import VARIAVEIS


@dataclass(frozen=True)
class WindowConfig:
    janela: int = 60
    sub_janela: int = 20
    stride: int = 10
    n_sub_janelas: int = 5
    horizonte: int = 15


def build(serie, config=WindowConfig()):
    valores = serie[VARIAVEIS].to_numpy(dtype=float)
    casos = serie["Qtde_Casos"].to_numpy(dtype=float)
    n_dias = len(valores)

    offset_alvo = config.janela - 1 + config.horizonte

    amostras = []
    alvos = []
    inicio = 0
    while inicio + offset_alvo < n_dias:
        sub_janelas = [
            valores[inicio + k * config.stride : inicio + k * config.stride + config.sub_janela]
            for k in range(config.n_sub_janelas)
        ]
        amostras.append(np.stack(sub_janelas))
        alvos.append(casos[inicio + offset_alvo])
        inicio += 1

    formato_vazio = (0, config.n_sub_janelas, config.sub_janela, len(VARIAVEIS))
    amostras = np.array(amostras) if amostras else np.empty(formato_vazio)
    return amostras, np.array(alvos)
