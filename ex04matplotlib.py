import matplotlib.pyplot as plt
import numpy as np

frutas = ['Maçã', 'Banana', 'Laranja', 'Uva']
vendas_segunda = [30, 45, 20, 25]
vendas_terca = [35, 40, 22, 30]

x = np.arange(len(frutas)) 
largura = 0.35  

plt.bar(x - largura/2, vendas_segunda, largura, label='Segunda-feira')
plt.bar(x + largura/2, vendas_terca, largura, label='Terça-feira')

plt.ylabel('Quantidade Vendida')
plt.title('Comparação de Vendas: Segunda vs. Terça')
plt.xticks(x, frutas)
plt.legend()

plt.show()