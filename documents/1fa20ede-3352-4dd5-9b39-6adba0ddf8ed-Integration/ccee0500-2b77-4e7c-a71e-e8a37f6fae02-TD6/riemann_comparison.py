import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(1, 5, 400)
y = 1 / x**2

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(x, y, label='$f(x) = 1/x^2$', color='blue')
x_steps = np.arange(1, 5)
ax1.bar(x_steps, 1/x_steps**2, width=1, align='edge', alpha=0.3, ec='black', color='red', label='Aires des rectangles (borne sup.)')
ax1.set_title('Comparaison avec la somme supérieure')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.legend()
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.text(2.5, 0.4, r'$\sum_{n=1}^{4} \frac{1}{n^2} \geq \int_1^5 \frac{1}{x^2} dx$', ha='center')

ax2.plot(x, y, label='$f(x) = 1/x^2$', color='blue')
x_steps_lower = np.arange(1, 5)
ax2.bar(x_steps_lower, 1/(x_steps_lower+1)**2, width=1, align='edge', alpha=0.3, ec='black', color='green', label='Aires des rectangles (borne inf.)')
ax2.set_title('Comparaison avec la somme inférieure')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.legend()
ax2.grid(True, linestyle='--', alpha=0.6)
ax2.text(2.5, 0.4, r'$\sum_{n=2}^{5} \frac{1}{n^2} \leq \int_1^5 \frac{1}{x^2} dx$', ha='center')

fig.suptitle("Illustration de la comparaison série-intégrale pour $\sum 1/k^2$")
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('riemann_comparison.png')