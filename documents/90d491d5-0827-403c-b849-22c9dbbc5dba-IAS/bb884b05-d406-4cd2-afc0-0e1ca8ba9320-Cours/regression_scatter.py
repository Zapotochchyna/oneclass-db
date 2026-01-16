import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
X = np.linspace(0, 10, 500)
y = 0.5 * X + 2 + np.random.normal(0, 3, 500)

plt.figure(figsize=(8, 6))
plt.plot(X, y, 'x', color='black', markersize=4, alpha=0.7)
plt.xlabel('x')
plt.ylabel('y')
plt.ylim(-15, 15)
plt.grid(True)
plt.title('Données pour la régression')
plt.tight_layout()
plt.savefig('regression_scatter.png')