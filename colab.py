import matplotlib.pyplot as plt
# Seus dados
dados = [
    (32581, 5.00, 0.00),
    (32984, 4.30, 0.70),
    (33386, 2.87, 2.13),
    (33787, 1.92, 3.08),
    (34190, 1.29, 3.71),
    (34592, 0.86, 4.14),
    (34995, 0.58, 4.42),
    (35397, 0.39, 4.61),
    (35800, 0.26, 4.74),
    (36202, 0.17, 4.83),
    (36604, 0.12, 4.88),
    (37007, 0.08, 4.92),
    (37409, 0.05, 4.95),
    (37812, 0.03, 4.97),
    (38213, 0.02, 4.98),
    (38616, 0.01, 4.99),
    (39018, 0.01, 4.99),
    (39420, 0.01, 4.99)
]
# Separando os dados
x = [item[0] for item in dados]
y1 = [item[1] for item in dados]
y2 = [item[2] for item in dados]
# Criando o gráfico
plt.figure(figsize=(10, 6))
plt.plot(x, y1, label='Y1')
plt.plot(x, y2, label='Y2')
# Configurando rótulos e título
plt.xlabel('X')
plt.ylabel('Valores')
plt.title('Gráfico de Dispersão')
plt.legend()
plt.savefig('assets/grafico.png')
# Exibindo o gráfico
plt.grid(True)
plt.show()