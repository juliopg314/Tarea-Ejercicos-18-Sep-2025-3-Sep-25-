import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 400)

y = np.sqrt(x**2 + 1)

plt.figure(figsize=(8, 6))
plt.plot(x, y, label='f(x) = √(x² + 1)', color='orange')

plt.title('Gráfica de f(x) = √(x² + 1)')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()
plt.ylim(0, 6) 

plt.show()
