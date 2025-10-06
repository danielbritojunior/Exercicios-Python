import matplotlib.pyplot as plt


frutas = ['Maçã', 'Banana', 'Laranja', 'Uva']
quantidades = [30, 45, 20, 25]

plt.bar(frutas, quantidades)

for i in range(len(frutas)):
    plt.text(i, quantidades[i], str(quantidades[i]), ha='center', va='bottom')

plt.title('Quantidade de Frutas Vendidas')
plt.xlabel('Frutas')
plt.ylabel('Quantidade')

plt.show()