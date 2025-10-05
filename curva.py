import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2, 2, 400)

y = x**5 + 1

plt.figure(figsize=(8, 6))
plt.plot(x, y, label='f(x) = x⁵ + 1', color='purple')

plt.title('Gráfica de una Función Polinómica')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()

plt.show()
