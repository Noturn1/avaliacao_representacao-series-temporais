"""Codificadores: transformam um trecho da série em imagem de uma Representação.

Uso: `codificar("gasf", trecho)` com `trecho` `[15, 4]` → imagem `[64, 64, 4]`.
Novas Representações entram registrando-se em `CODIFICADORES`.
Ver CONTEXT.md (Representação, Codificador) e `_base.py` para o contrato.
"""

from ._base import TAMANHO_IMAGEM
from .espectral import cwt, stft
from .gramian import gadf, gasf

CODIFICADORES = {
    "gasf": gasf,
    "gadf": gadf,
    "stft": stft,
    "cwt": cwt,
}


def codificar(nome, trecho):
    try:
        codificador = CODIFICADORES[nome]
    except KeyError:
        raise KeyError(
            f"Codificador desconhecido: {nome!r}. Disponíveis: {sorted(CODIFICADORES)}"
        ) from None
    return codificador(trecho)


__all__ = ["CODIFICADORES", "TAMANHO_IMAGEM", "codificar"]
