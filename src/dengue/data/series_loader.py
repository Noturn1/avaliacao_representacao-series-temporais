"""Carrega a série diária de Cascavel a partir de um CSV.

A base **não tem coluna de data** (ver "Resolved ambiguities" no CONTEXT.md):
cada linha é um dia, em ordem, a partir de `inicio` (01/01/2007 por padrão — a
base completa tem 6.575 linhas = 01/01/2007 a 31/12/2024). O loader reconstrói o
índice diário para permitir o split por data (treino → 30/06/2022).

Como a contiguidade não pode mais ser verificada pelas datas, a defesa em
profundidade passa a ser nos **valores**: qualquer célula vazia ou não numérica
(ex.: números corrompidos por formatação regional do Excel) falha alto, com a
coluna e as linhas afetadas, em vez de virar NaN silenciosamente.
"""

import pandas as pd

VARIAVEIS = ["Precipitacao", "Temp_media", "Umidade_rel", "Qtde_Casos"]
INICIO_PADRAO = "2007-01-01"


class SeriesDataError(Exception):
    """Levantada quando a série tem valores faltantes ou não numéricos."""


def load(csv_path, inicio=INICIO_PADRAO):
    bruto = pd.read_csv(csv_path, dtype=str)
    serie = _converte_para_numerico(bruto[VARIAVEIS])
    serie.index = pd.date_range(inicio, periods=len(serie), freq="D")
    return serie


def _converte_para_numerico(df):
    convertido = df.apply(pd.to_numeric, errors="coerce")
    problemas = []
    for coluna in VARIAVEIS:
        ruins = convertido.index[convertido[coluna].isna()]
        if len(ruins):
            exemplos = df[coluna].iloc[ruins[:3]].tolist()
            problemas.append(
                f"{coluna}: {len(ruins)} valor(es) inválido(s) nas linhas "
                f"{list(ruins[:5])}{'…' if len(ruins) > 5 else ''} (ex.: {exemplos})"
            )
    if problemas:
        raise SeriesDataError("Série com valores faltantes ou não numéricos:\n" + "\n".join(problemas))
    return convertido.astype(float)
