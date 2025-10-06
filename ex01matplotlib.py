import matplotlib.pyplot as plt

dias = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
temperatura = [22, 24, 19, 23, 25, 20, 18]

plt.plot(dias, temperatura)
plt.title("Temperatura ao longo da semana")
plt.xlabel("Dias da Semana")
plt.ylabel("Temperatura em Celsius")
plt.show()