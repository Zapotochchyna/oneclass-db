import matplotlib.pyplot as plt
import numpy as np

def F(x):
    if x < 1:
        return 0
    elif 1 <= x <= 2:
        return (1/7) * (x**3 - 1)
    else:
        return 1

x_vals = np.linspace(0, 3, 400)
y_vals = np.array([F(x) for x in x_vals])

plt.figure(figsize=(6, 4))
plt.plot(x_vals, y_vals, 'b-')

# Highlight the specific point
x_point = 1.5
y_point = F(x_point)
plt.plot(x_point, y_point, 'ro')
plt.text(x_point, y_point + 0.05, f'$({x_point:.1f}, {y_point:.3f}) \\approx (3/2, 19/56)$', horizontalalignment='center')

plt.xlabel('x')
plt.ylabel('F(x)')
plt.title('Fonction de Répartition Cumulative')
plt.grid(True)
plt.xlim(0, 3)
plt.ylim(-0.1, 1.1)
plt.savefig('cdf_plot_4_15.png')