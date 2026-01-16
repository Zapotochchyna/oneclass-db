import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 200)
f = np.sin(x/2) + 0.1 * x
epsilon = 0.5

g_n = f + epsilon
h_n = f - epsilon

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x, f, 'r-', label=r'$f$', linewidth=2)
ax.plot(x, g_n, 'g--', label=r'$f+\epsilon$')
ax.plot(x, h_n, 'b--', label=r'$f-\epsilon$')
ax.fill_between(x, g_n, h_n, color='gray', alpha=0.2)

# A sample fn inside the tube
f_n_sample = f + epsilon * np.sin(2*x) * 0.7
ax.plot(x, f_n_sample, color='orange', label=r'$f_n$ pour $n$ grand')


ax.set_xticks([0, 5, 10])
ax.set_xticklabels(['a', r'$x_1$', 'b'])
ax.set_yticks([])
ax.set_xlabel('x')
ax.set_ylabel('y', rotation=0)
ax.legend()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('convergence_uniforme.png')