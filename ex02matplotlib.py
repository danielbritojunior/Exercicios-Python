import matplotlib.pyplot as plt

dias = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
temperatura = [22, 24, 19, 23, 25, 20, 18]

plt.title("Temperatura ao longo da semana")
plt.xlabel("Dias da Semana")
plt.ylabel("Temperatura em Celsius")
plt.plot(dias, temperatura, color='red', linestyle="--", linewidth=2, label="Temperatura (C)")
plt.legend()
plt.show()
