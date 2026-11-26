import numpy as np
import matplotlib.pyplot as plt

def Tent(p, x):
    if x < 0.5:
        return p * x
    else:
        return p * (1 - x)

# Parámetro p para el mapa de tienda (entre 0 y 2)
p_vals = np.linspace(0.0, 2.0, 1000)
x0 = 0.2  # Usamos un valor distinto de 0.5 para que no colapse a 0
n = 1000

plt.figure(figsize=(10, 7))

for p in p_vals:
    y = [x0]
    for i in range(1, n):
        y.append(Tent(p, y[i - 1]))

    # Graficamos solo los últimos estados (órbita atrayente)
    y_estables = y[900:]
    plt.plot([p] * len(y_estables), y_estables, ',k', alpha=0.25)

plt.title('Diagrama de Bifurcación - Mapa de Tienda')
plt.xlabel(r'$p$')
plt.ylabel(r'$x$')
plt.grid(True, alpha=0.3)
plt.savefig('figures/tent_bifurcation.png', dpi=300)
plt.show()
