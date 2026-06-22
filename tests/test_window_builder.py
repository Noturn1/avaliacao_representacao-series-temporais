import numpy as np
import pandas as pd

from dengue.data.series_loader import VARIAVEIS
from dengue.data.window_builder import build, WindowConfig


def _serie(n):
    """Série diária sintética de n dias; cada variável vale 0..n-1 por dia."""
    idx = pd.date_range("2007-01-01", periods=n, freq="D")
    dados = {v: np.arange(n, dtype=float) for v in VARIAVEIS}
    return pd.DataFrame(dados, index=idx)


def test_build_produz_shape_e_numero_de_amostras_corretos():
    # janela=60, alvo em offset 59+15=74 → s válido em 0..(80-1-74)=5 → 6 amostras
    serie = _serie(80)

    amostras, alvos = build(serie)

    assert amostras.shape == (6, 5, 20, 4)
    assert alvos.shape == (6,)


def test_cada_amostra_sao_cinco_subjanelas_de_20_dias_stride_10():
    serie = _serie(80)

    amostras, _ = build(serie)

    # valor[s,k,d,var] = índice do dia = s + k*10 + d (todas as variáveis valem o dia)
    s, k, d = np.indices((6, 5, 20))
    esperado_por_dia = s + k * 10 + d
    esperado = np.repeat(esperado_por_dia[..., None], 4, axis=-1)
    np.testing.assert_array_equal(amostras, esperado)


def test_alvo_e_casos_a_horizonte_dias_do_fim_da_janela():
    serie = _serie(80)

    _, alvos = build(serie)

    # alvo da amostra s = Qtde_Casos no índice s + (60-1) + 15 = s + 74
    np.testing.assert_array_equal(alvos, np.arange(74, 80, dtype=float))


def test_descarta_janelas_que_cruzariam_o_fim_da_serie():
    # offset do alvo = 74; com 75 dias cabe exatamente 1 amostra (s=0, alvo no dia 74)
    amostras, alvos = build(_serie(75))
    assert amostras.shape == (1, 5, 20, 4)
    assert alvos.shape == (1,)

    # com 74 dias nenhuma janela tem alvo dentro da série
    amostras_vazio, alvos_vazio = build(_serie(74))
    assert amostras_vazio.shape == (0, 5, 20, 4)
    assert alvos_vazio.shape == (0,)
