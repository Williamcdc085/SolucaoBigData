#Microatividade 1 - Descrevendo Como ler um arquivo em CSV usando a biblioteca pandas(Python)

#Importando a biblioteca pandas
import pandas as pd
#declaração de variável para armazenar os dados do arquivo CSV
dados = None
#Leitura do arquivo em CSV e Print dos dados na tela.
dados = pd.read_csv(r"D:\Trabalho_Pratico_DGT2823\conjuto.csv",
sep=";",
engine="python",
encoding="utf-8")

print(dados)

# Microatividade 2 - Subconjunto de dados a partir de um conjunto existente.

subconjunto = dados.loc[:, ["Duration", "Pulse","Maxpulse"]]
print(subconjunto)

# Micro atividade 3 - Descrever como configurar o número máximo de linhas a serem exibidas na visualização de um conjunto de dados.

# Configurando o número máximo de linhas a serem exibidas.
pd.set_option("display.max_rows", 9999)
dados = pd.read_csv(r"D:\Trabalho_Pratico_DGT2823\conjuto.csv",
sep=";",
engine="python",
encoding="utf-8")
# Imprimindo o conjunto de dados com o número máximo de linhas configurado.
print(dados.to_string())

# Micro atividade 4 - Como exibir as primeiras e últimas "N" linhas de um conjunto de dados.

# Exibindo as primeiras 10 linhas do conjunto de dados.
print(dados.head(10))


# Exibindo as últimas 10 linhas do conjunto de dados.
print(dados.tail(10))

# Micro atividade 5 - Exibir informações gerais sobre as colunas, linhas e dados de um conjunto de dados.

# Exibindo informações gerais sobre as colunas, linhas e dados do arquivo CSV.
print(dados.info())

# Exibindo total de linhas e colunas.
print("=======Total de linhas e colunas:=======")
print("Total de linhas:", dados.shape[0])
print("Total de colunas:", dados.shape[1])

# Exibir valores nulos.
print("=======Valores nulos:=======")
print(dados.isnull().sum())
print("Total de valores nulos:", dados.isnull().sum().sum())

# Exibir tipos de dados de cada coluna.
print("=======Tipos de dados de cada coluna:=======")
print(dados.dtypes)

# Exibir dados da quantidade de memória utilizada pelo conjunto de dados.
print("=======Quantidade de memória utilizada:=======")
memoria = dados.memory_usage(deep=True).sum()
print(f"memória utilizada:{memoria / 1024:.2f} KB")
