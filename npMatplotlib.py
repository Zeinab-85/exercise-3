import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 400)

y_cubic = x**3
y_cos   = np.cos(1.2 * x)
y_gauss = np.exp(-x**2)

plt.figure(1)
plt.plot(x, y_cubic, 'b--', linewidth=2)
plt.title('Plot of x^3')
plt.xlabel('x')
plt.ylabel('f(x)')
#########################################################################
plt.figure(2)
plt.plot(x, y_cos,   'g--', linewidth=2, label='cos(1.2*x)')
plt.plot(x, y_gauss, 'r-',  linewidth=2, label='exp(-x^2)')
plt.title('Plot of Mathematical Functions')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True, linestyle='-', alpha=0.3)
plt.legend()
#########################################################################
plt.figure(3)
plt.plot(x, y_cubic, 'b--', linewidth=2)
plt.fill_between(x, 0, y_cubic, color='c', alpha=0.35)
plt.title('Plot of x^3')
plt.xlabel('x')
plt.ylabel('f(x)')
#########################################################################
plt.show()
