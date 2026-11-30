"""Visualiza as Representações de um trecho de 15 dias da base real.

Uso (a partir da raiz do repositório):

    ./venv/bin/python scripts/visualizar_representacoes.py --data 2022-04-25
    ./venv/bin/python scripts/visualizar_representacoes.py --data 2015-02-10 --saida outputs/verao2015.png

Gera uma figura com:
  - linha 1: a série crua dos 15 dias (as 4 variáveis), para comparar com as imagens;
  - linhas seguintes: uma por Representação (GASF, GADF, STFT, CWT), uma coluna por
    variável — exatamente os 4 canais da imagem `[64, 64, 4]` que o modelo recebe.

Escalonamento: igual ao pipeline — `Scaler` ajustado só nos dias de treino
(até 30/06/2022). **Ferramenta de inspeção, não de treino:** a base tem linhas
corrompidas (jun–jul/2022) que o `SeriesLoader` recusa; aqui elas são ignoradas
no ajuste do `Scaler`, e um trecho que as contenha é recusado.
"""

import argparse
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from dengue.data.scaler import Scaler  # noqa: E402
from dengue.data.series_loader import INICIO_PADRAO, VARIAVEIS  # noqa: E402
from dengue.encoders import CODIFICADORES, codificar  # noqa: E402

DIAS = 15
FIM_TREINO = "2022-06-30"


def _le_base(caminho):
    bruto = pd.read_csv(caminho, dtype=str)[VARIAVEIS]
    serie = bruto.apply(pd.to_numeric, errors="coerce")
    serie.index = pd.date_range(INICIO_PADRAO, periods=len(serie), freq="D")
    return serie


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data", required=True, help="último dia do trecho de 15 dias (AAAA-MM-DD)")
    p.add_argument("--csv", default=str(RAIZ / "data" / "Dados 2007-2024.csv"))
    p.add_argument("--saida", default=str(RAIZ / "outputs" / "representacoes.png"))
    args = p.parse_args()

    serie = _le_base(args.csv)
    fim = pd.Timestamp(args.data)
    trecho_df = serie.loc[fim - pd.Timedelta(days=DIAS - 1) : fim]
    if len(trecho_df) != DIAS:
        sys.exit(f"Trecho incompleto: {args.data} precisa de {DIAS} dias dentro de "
                 f"{serie.index[0].date()}..{serie.index[-1].date()}.")
    if trecho_df.isna().any().any():
        sys.exit(f"O trecho terminado em {args.data} contém valores corrompidos; escolha outra data.")

    treino = serie.loc[:FIM_TREINO].dropna()
    scaler = Scaler().fit(treino.to_numpy())
    trecho = scaler.transform(trecho_df.to_numpy())

    nomes = list(CODIFICADORES)
    fig, eixos = plt.subplots(len(nomes) + 1, len(VARIAVEIS), figsize=(3 * len(VARIAVEIS), 3 * (len(nomes) + 1)))

    for c, var in enumerate(VARIAVEIS):
        ax = eixos[0, c]
        ax.plot(trecho_df.index.day, trecho_df[var].to_numpy(), marker="o", ms=3)
        ax.set_title(var, fontsize=10)
        ax.tick_params(labelsize=7)
    eixos[0, 0].set_ylabel("série crua", fontsize=10)

    for r, nome in enumerate(nomes, start=1):
        imagem = codificar(nome, trecho)
        for c in range(len(VARIAVEIS)):
            ax = eixos[r, c]
            im = ax.imshow(imagem[..., c], cmap="viridis", origin="lower")
            ax.set_xticks([])
            ax.set_yticks([])
            fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04).ax.tick_params(labelsize=6)
        eixos[r, 0].set_ylabel(nome.upper(), fontsize=10)

    inicio = trecho_df.index[0].date()
    fig.suptitle(f"Representações do trecho {inicio} → {fim.date()} (imagens 64×64, 1 canal por variável)")
    fig.tight_layout()
    saida = Path(args.saida)
    saida.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(saida, dpi=90)
    print(f"Figura salva em {saida}")


if __name__ == "__main__":
    main()
