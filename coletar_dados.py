"""Baixa Selic, IPCA e dólar da API pública do Banco Central (SGS).

Uso: python coletar_dados.py
Salva um CSV por série na pasta dados/.
"""
from pathlib import Path

import pandas as pd
import requests

URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
SERIES = {
    "selic": 432,  # meta da taxa Selic, % ao ano (diária)
    "ipca": 433,   # inflação, % no mês (mensal)
    "dolar": 1,    # dólar comercial de venda, R$ (dias úteis)
}
ANO_INICIAL = 2005
ANO_FINAL = 2026
PASTA = Path(__file__).parent / "dados"


def baixar_serie(codigo):
    """Baixa uma série em blocos de 5 anos, pois a API limita séries diárias a 10."""
    partes = []
    for inicio in range(ANO_INICIAL, ANO_FINAL + 1, 5):
        fim = min(inicio + 4, ANO_FINAL)
        resposta = requests.get(
            URL.format(codigo=codigo),
            params={
                "formato": "json",
                "dataInicial": f"01/01/{inicio}",
                "dataFinal": f"31/12/{fim}",
            },
            timeout=60,
        )
        resposta.raise_for_status()
        partes.append(pd.DataFrame(resposta.json()))
    return pd.concat(partes, ignore_index=True)


def montar_tabela_mensal():
    """Junta as três séries em uma linha por mês, usando a média do mês."""
    colunas = {}
    for nome in SERIES:
        tabela = pd.read_csv(PASTA / f"{nome}.csv")
        data = pd.to_datetime(tabela["data"], format="%d/%m/%Y")
        colunas[nome] = tabela["valor"].groupby([data.dt.year, data.dt.month]).mean()
    # dropna tira o mês mais recente, que ainda não tem IPCA divulgado
    mensal = pd.DataFrame(colunas).dropna().round(2)
    mensal.index.names = ["ano", "mes"]
    return mensal.reset_index()


if __name__ == "__main__":
    PASTA.mkdir(exist_ok=True)
    for nome, codigo in SERIES.items():
        tabela = baixar_serie(codigo)
        tabela.to_csv(PASTA / f"{nome}.csv", index=False)
        print(f"{nome}: {len(tabela)} linhas, até {tabela['data'].iloc[-1]}")
    montar_tabela_mensal().to_csv(PASTA / "economia.csv", index=False)
