import numpy as np
import matplotlib.pyplot as plt

x1 = np.linspace(-10, -2.01, 200)
y1 = (x1 + 1) / (x1 + 2)

x2 = np.linspace(-1.99, 10, 200)
y2 = (x2 + 1) / (x2 + 2)

plt.figure(figsize=(8, 6))
plt.plot(x1, y1, color='green')
plt.plot(x2, y2, color='green', label='f(x) = (x+1)/(x+2)')

plt.axvline(x=-2, color='k', linestyle='--', label='Asíntota vertical x=-2')
plt.axhline(y=1, color='r', linestyle='--', label='Asíntota horizontal y=1')

plt.title('Gráfica de una Función Racional')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()
plt.ylim(-10, 10)

plt.show()
