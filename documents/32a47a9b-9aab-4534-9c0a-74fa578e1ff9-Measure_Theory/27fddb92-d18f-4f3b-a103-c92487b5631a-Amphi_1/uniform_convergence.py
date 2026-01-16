import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 200)
f_x = np.sin(x/2) + 0.1 * x
epsilon = 0.5
f_n_x = f_x + epsilon * 0.7 * np.sin(x*2)

fig, ax = plt.subplots(figsize=(8, 5))

# Plot f(x)
ax.plot(x, f_x, 'k-', label='$f(x)$', lw=2)

# Plot the epsilon tube
ax.fill_between(x, f_x - epsilon, f_x + epsilon, color='gray', alpha=0.3)
ax.plot(x, f_x - epsilon, 'k--', lw=1)
ax.plot(x, f_x + epsilon, 'k--', lw=1)
ax.text(10.1, f_x[-1] + epsilon, '$f+\epsilon$', va='center')
ax.text(10.1, f_x[-1] - epsilon, '$f-\epsilon$', va='center')

# Plot f_n(x)
ax.plot(x, f_n_x, 'r-', label='$f_n(x)$', lw=1.5)

ax.set_xticks([0, 10])
ax.set_xticklabels(['a', 'b'])
ax.set_yticks([])
ax.set_xlabel('x')
ax.set_ylabel('y', rotation=0)
ax.legend()
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

plt.tight_layout()
plt.savefig('uniform_convergence.png')