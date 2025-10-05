import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 400)

y = np.tanh(x)

plt.figure(figsize=(8, 6))
plt.plot(x, y, label='f(x) = tanh(x)', color='blue')

plt.axhline(y=1, color='r', linestyle='--', label='Asíntota y=1')
plt.axhline(y=-1, color='r', linestyle='--', label='Asíntota y=-1')

plt.title('Gráfica de la Tangente Hiperbólica')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()

plt.show()
