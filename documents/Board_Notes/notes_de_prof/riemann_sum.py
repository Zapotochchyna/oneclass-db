import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return np.sin(x) + 2

x_range = np.linspace(0, 8, 400)
y_range = f(x_range)

sigma = np.linspace(0, 8, 9)
xi = [(sigma[i] + sigma[i+1]) / 2 for i in range(len(sigma)-1)] # Midpoints

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(x_range, y_range, 'b-', label='f(x)')

# Lower Darboux sum
for i in range(len(sigma)-1):
    mj = np.min(f(np.linspace(sigma[i], sigma[i+1], 50)))
    ax.add_patch(plt.Rectangle((sigma[i], 0), sigma[i+1]-sigma[i], mj, color='orange', alpha=0.3, edgecolor='black'))

# Upper Darboux sum
for i in range(len(sigma)-1):
    Mj = np.max(f(np.linspace(sigma[i], sigma[i+1], 50)))
    ax.add_patch(plt.Rectangle((sigma[i], mj), sigma[i+1]-sigma[i], Mj-mj, color='cyan', alpha=0.3, edgecolor='black', hatch='/'))

# Riemann sum
for i in range(len(sigma)-1):
    ax.add_patch(plt.Rectangle((sigma[i], 0), sigma[i+1]-sigma[i], f(xi[i]), color='green', alpha=0.5, edgecolor='black'))

ax.plot([], [], color='orange', alpha=0.5, label='Somme de Darboux inférieure')
ax.plot([], [], color='cyan', alpha=0.5, label='Somme de Darboux supérieure')
ax.plot([], [], color='green', alpha=0.5, label='Somme de Riemann')

ax.legend()
plt.title(r'$D_-(f,\sigma) \leq \mathcal{R}(f,\sigma,x) \leq D_+(f,\sigma)$')
plt.xlabel('x')
plt.ylabel('y')
plt.ylim(0, 4)
plt.savefig('riemann_sum.png')