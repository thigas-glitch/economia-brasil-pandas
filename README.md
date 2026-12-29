# Economia do Brasil com pandas (2005 a 2026)

Análise de dados públicos do Banco Central sobre inflação, juros e dólar.

## Principais resultados

- **Inflação:** 2015 teve a maior média (0,85% ao mês), seguido de 2021 (0,80%).
- **Juros (Selic):** a média do ano foi de 19,13% em 2005 a 2,89% em 2020.
- **Dólar:** o preço médio passou de R$ 2,43 em 2005 para R$ 5,59 em 2025.
- **Pandemia:** ao longo de 2020, os juros caíram de 4,50% para 2% e o dólar subiu de R$ 4,15 para R$ 5,15.
- **Época do ano:** a inflação costuma ser maior em fevereiro e menor em agosto.

Os dados de 2026 vão até novembro.

## Arquivos

- `economia_pandas.ipynb`: a análise, feita só com pandas.
- `dados/economia.csv`: a tabela usada, com uma linha por mês.
- `coletar_dados.py`: baixa os dados do Banco Central e monta a tabela.

## Como rodar

```
pip install -r requirements.txt
```

Depois, abra `economia_pandas.ipynb` e rode as células de cima para baixo.

## Fonte

Banco Central do Brasil (SGS): séries 432 (meta da Selic), 433 (IPCA) e 1 (dólar comercial, venda).
