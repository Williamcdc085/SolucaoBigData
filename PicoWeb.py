import pandas as pd
import numpy as np
#declaração de variável para armazenar os dados do arquivo CSV
Bdados = None
#Leitura do arquivo em CSV e Print dos dados na tela.
Bdados = pd.read_csv(r"D:\Trabalho_Pratico_DGT2823\conjuto.csv",
sep=";",
engine="python",
encoding="utf-8")
print(Bdados)

#Informações gerais.
print(Bdados.info())

print("Exibindo primeiras  linhas e últimas  linhas do conjunto de dados.")
print(Bdados.head())
print(Bdados.tail())

#Realizando copia dos dados em uma nova variável para realização de categorização dos dados. 
Copi = Bdados.loc[:, ["Duration", "Date", "Pulse", "Maxpulse", "Calories"]]
print(Copi)

#Conferindo a existencia de valores nulos.
print(Copi.isnull().sum())
#Substituindo os valores nulos por 0.
Copi['Calories'] = Copi["Calories"].fillna(0)
print("após subistituir os valore nulos de Calories por 0")
print(Copi)
#subistituindo os valores nulos da coluna Date por 1900/01/01.
Copi["Date"] = Copi["Date"].fillna("1900/01/01")
print("após subistituir os valore nulos de data")
print(Copi)

""" #transformando dados da coluna Date para o formato datetime.
Copi["Date"] = pd.to_datetime(Copi["Date"], format="%Y/%m/%d")
print(Copi) """

#subistituindo da coluna Date o valor 1900/01/01 por NaN.
Copi["Date"] = Copi["Date"].replace("1900/01/01", np.nan)
print("após subistituir os valore nulos de data por NaN")
print(Copi)


"""#transformando novamente os dados da coluna Date para o formato datetime.
Copi['Date'] = Copi['Date'].str.replace("'", "", regex=False)
Copi['Date'] = pd.to_datetime(Copi['Date'], format="%Y/%m/%d")
print(Copi)"""

print("===transformando o valor 20201226 para o formato datetime.===")
Copi['Date'] = Copi['Date'].str.replace("'", "", regex=False)
Copi['Date'] = Copi['Date'].replace('20201226', '2020/12/26')
Copi['Date'] = pd.to_datetime(Copi['Date'], format="%Y/%m/%d")
print(Copi)

#Excluir valores nulos da coluna Date.
Copi = Copi.dropna(subset=['Date'])
print("====após excluir os valores nulos da coluna Date===")
print(Copi)