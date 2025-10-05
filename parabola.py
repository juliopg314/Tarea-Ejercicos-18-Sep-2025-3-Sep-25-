import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-4, 4, 400)

y = -3 * x**2 + 7

plt.figure(figsize=(8, 6))
plt.plot(x, y, label='f(x) = -3x² + 7', color='red')

plt.plot(0, 7, 'ko', label='Vértice (0, 7)') 

plt.title('Gráfica de una Función Cuadrática')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()

plt.show()
