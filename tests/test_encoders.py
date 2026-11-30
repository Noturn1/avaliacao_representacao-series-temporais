import numpy as np
import pytest

from dengue.encoders import CODIFICADORES, TAMANHO_IMAGEM, codificar
from dengue.encoders.gramian import gadf_1d, gasf_1d

DIAS = 15
N_VARIAVEIS = 4
NOMES = ["gasf", "gadf", "stft", "cwt"]


def _trecho(semente=0):
    """Trecho sintético de 15 dias × 4 variáveis já escalonado em [0,1]."""
    return np.random.default_rng(semente).random((DIAS, N_VARIAVEIS))


def test_registro_contem_as_quatro_primeiras_representacoes():
    assert set(NOMES) <= set(CODIFICADORES)


@pytest.mark.parametrize("nome", NOMES)
def test_saida_e_64x64_com_um_canal_por_variavel(nome):
    imagem = codificar(nome, _trecho())

    assert imagem.shape == (TAMANHO_IMAGEM, TAMANHO_IMAGEM, N_VARIAVEIS)
    assert np.isfinite(imagem).all()


@pytest.mark.parametrize("nome", NOMES)
def test_codificacao_e_deterministica(nome):
    np.testing.assert_array_equal(codificar(nome, _trecho()), codificar(nome, _trecho()))


@pytest.mark.parametrize("nome", NOMES)
def test_canais_sao_independentes(nome):
    # Mudar só a variável 0 não pode alterar os canais das outras variáveis.
    a = _trecho()
    b = a.copy()
    b[:, 0] = np.linspace(0, 1, DIAS)

    ia, ib = codificar(nome, a), codificar(nome, b)

    assert not np.allclose(ia[..., 0], ib[..., 0])
    np.testing.assert_array_equal(ia[..., 1:], ib[..., 1:])


@pytest.mark.parametrize("nome", NOMES)
def test_trecho_constante_nao_gera_nan(nome):
    # Comum na base: 15 dias seguidos com zero casos ou sem chuva.
    imagem = codificar(nome, np.zeros((DIAS, N_VARIAVEIS)))

    assert np.isfinite(imagem).all()


def test_codificador_desconhecido_falha_alto():
    with pytest.raises(KeyError, match="desconhecid"):
        codificar("nao-existe", _trecho())


def test_trecho_com_formato_errado_falha_alto():
    with pytest.raises(ValueError):
        codificar("gasf", np.zeros(DIAS))


# --- Gramian: propriedades matemáticas antes do redimensionamento ---


def test_gasf_e_simetrica_e_diagonal_codifica_o_valor():
    x = np.linspace(0, 1, DIAS)
    g = gasf_1d(x)

    np.testing.assert_allclose(g, g.T)
    # cos(2φ) = 2x̃² − 1, com x̃ = 2x − 1
    x_til = 2 * x - 1
    np.testing.assert_allclose(np.diag(g), 2 * x_til**2 - 1, atol=1e-12)


def test_gadf_e_antissimetrica_com_diagonal_nula():
    g = gadf_1d(np.linspace(0, 1, DIAS))

    np.testing.assert_allclose(g, -g.T)
    np.testing.assert_allclose(np.diag(g), 0, atol=1e-12)


def test_gramian_bate_com_a_definicao_por_angulos():
    x = np.random.default_rng(1).random(DIAS)
    phi = np.arccos(2 * x - 1)

    np.testing.assert_allclose(gasf_1d(x), np.cos(phi[:, None] + phi[None, :]), atol=1e-12)
    np.testing.assert_allclose(gadf_1d(x), np.sin(phi[:, None] - phi[None, :]), atol=1e-12)


def test_gramian_preserva_amplitude_entre_trechos():
    # Reescalar por trecho faria 0..0,01 e 0..1 virarem a mesma imagem.
    baixo = np.linspace(0, 0.01, DIAS)
    alto = np.linspace(0, 1, DIAS)

    assert not np.allclose(gasf_1d(baixo), gasf_1d(alto))


def test_gramian_satura_valores_fora_de_0_1():
    # No teste, um surto maior que o máximo do treino escala acima de 1.
    g = gasf_1d(np.full(DIAS, 1.7))

    np.testing.assert_allclose(g, gasf_1d(np.ones(DIAS)))


# --- Espectrais ---


def test_stft_e_cwt_sao_magnitudes_nao_negativas():
    for nome in ("stft", "cwt"):
        assert (codificar(nome, _trecho()) >= 0).all()


def test_stft_distingue_oscilacao_rapida_de_lenta():
    t = np.arange(DIAS)
    lenta = 0.5 + 0.5 * np.sin(2 * np.pi * t / 15)
    rapida = 0.5 + 0.5 * np.sin(2 * np.pi * t / 3)
    trecho = np.column_stack([lenta, rapida, lenta, rapida])

    imagem = codificar("stft", trecho)

    assert not np.allclose(imagem[..., 0], imagem[..., 1])
