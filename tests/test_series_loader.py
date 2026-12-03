import pandas as pd
import pytest

from dengue.data.series_loader import load, SeriesDataError, VARIAVEIS


def _escreve_csv(caminho, precipitacao, temp, umidade, casos):
    # A base real não tem coluna de data: cada linha é um dia, em ordem.
    pd.DataFrame(
        {
            "Precipitacao": precipitacao,
            "Temp_media": temp,
            "Umidade_rel": umidade,
            "Qtde_Casos": casos,
        }
    ).to_csv(caminho, index=False)


def test_load_retorna_serie_diaria_com_quatro_variaveis(tmp_path):
    csv = tmp_path / "serie.csv"
    _escreve_csv(
        csv,
        precipitacao=[17, 0, 12],
        temp=[23.72, 23.506, 22.956],
        umidade=[78.016, 78.595, 69.431],
        casos=[2, 8, 4],
    )

    serie = load(csv)

    assert list(serie.columns) == VARIAVEIS
    assert len(serie) == 3
    assert (serie.dtypes == float).all()


def test_load_atribui_um_dia_por_linha_a_partir_do_inicio(tmp_path):
    csv = tmp_path / "serie.csv"
    _escreve_csv(csv, [0, 0, 0], [20, 21, 22], [70, 71, 72], [2, 8, 4])

    serie = load(csv)

    assert isinstance(serie.index, pd.DatetimeIndex)
    assert serie.index[0] == pd.Timestamp("2007-01-01")
    assert serie.index.freqstr == "D"
    assert serie.loc["2007-01-02", "Qtde_Casos"] == 8


def test_load_aceita_outra_data_de_inicio(tmp_path):
    csv = tmp_path / "serie.csv"
    _escreve_csv(csv, [0, 0], [20, 21], [70, 71], [1, 2])

    serie = load(csv, inicio="2010-03-01")

    assert serie.index[-1] == pd.Timestamp("2010-03-02")


def test_load_falha_alto_em_valor_nao_numerico(tmp_path):
    # Caso real: números corrompidos por formatação regional (ex.: "1.595.629.411.764.700").
    csv = tmp_path / "serie_corrompida.csv"
    _escreve_csv(
        csv,
        precipitacao=[0, 0, 0],
        temp=[23.72, "1.595.629.411.764.700", 22.956],
        umidade=[78.016, 78.595, 69.431],
        casos=[2, 8, 4],
    )

    with pytest.raises(SeriesDataError, match="Temp_media"):
        load(csv)


def test_load_falha_alto_em_valor_faltante(tmp_path):
    csv = tmp_path / "serie_faltante.csv"
    _escreve_csv(csv, [0, None, 0], [20, 21, 22], [70, 71, 72], [2, 8, 4])

    with pytest.raises(SeriesDataError, match="Precipitacao"):
        load(csv)
