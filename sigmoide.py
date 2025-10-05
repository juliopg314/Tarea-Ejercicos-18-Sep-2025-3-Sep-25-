import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-7, 7, 400)

y = 1 / (1 + np.exp(-x))

plt.figure(figsize=(8, 6))
plt.plot(x, y, label='f(x) = 1 / (1 + e⁻ˣ)', color='green')

plt.axhline(y=1, color='r', linestyle='--', label='Asíntota y=1')
plt.axhline(y=0, color='r', linestyle='--', label='Asíntota y=0')

plt.title('Gráfica de la Función Sigmoide')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()

plt.show()
