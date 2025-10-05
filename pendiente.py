import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 400)

y = -3 * x + 4

plt.figure(figsize=(8, 6))
plt.plot(x, y, label='f(x) = -3x + 4', color='blue')

plt.title('Gráfica de una Función Lineal')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()

plt.show()
