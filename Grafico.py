import pandas as pd
import matplotlib.pyplot as plt


import matplotlib.pyplot as plt
import pandas as pd

# Lê o arquivo CSV (substitua 'dados.csv' pelo nome real do seu arquivo)
df = pd.read_csv('Vendas_mês.csv')
print(df)

# Cria o gráfico de linhas usando a coluna vendas_mes
df.plot(x='Mês', y=["Vendas_Produto_A", "Vendas_Produto_B", "Vendas_Produto_C"], title="Vendas por Mês")
plt.show()

# Adiciona título e rótulos aos eixos
plt.title('Gráfico de Vendas por Mês')
plt.xlabel('Meses')
plt.ylabel('Vendas')

# Mostra o gráfico na tela
plt.show()

