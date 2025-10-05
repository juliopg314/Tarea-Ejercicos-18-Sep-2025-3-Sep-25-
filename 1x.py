import numpy as np
import matplotlib.pyplot as plt

x_neg = np.linspace(-5, -0.1, 200)
y_neg = 1 / x_neg

x_pos = np.linspace(0.1, 5, 200)
y_pos = 1 / x_pos

plt.figure(figsize=(8, 6))
plt.plot(x_neg, y_neg, color='purple')
plt.plot(x_pos, y_pos, color='purple', label='f(x) = 1/x')

plt.axvline(x=0, color='r', linestyle='--', label='Asíntota x=0')
plt.axhline(y=0, color='r', linestyle='--', label='Asíntota y=0')

plt.title('Gráfica de f(x) = 1/x')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()
plt.ylim(-5, 5) 

plt.show()
