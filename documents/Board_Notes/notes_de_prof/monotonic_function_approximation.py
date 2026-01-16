import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(8, 4))

a = 0
b = 10
x = np.linspace(a, b, 500)

# Monotonic function (e.g., increasing sigmoid-like function)
f_mono = lambda t: 1 / (1 + np.exp(-(t - (a + b) / 2))) * 4 + 1
y_f_mono = f_mono(x)

# Define epsilon and corresponding steps
epsilon_vis = 0.5
min_val = f_mono(a)
max_val = f_mono(b)

# Define step function by dividing x-axis
num_uniform_steps = 10
uniform_x_coords = np.linspace(a, b, num_uniform_steps + 1)
g_eps_y_vals = f_mono(uniform_x_coords[:-1]) # Values at left endpoints
g_eps_plot_x = []
g_eps_plot_y = []
for i in range(len(uniform_x_coords) - 1):
    g_eps_plot_x.append(uniform_x_coords[i])
    g_eps_plot_y.append(g_eps_y_vals[i])
    g_eps_plot_x.append(uniform_x_coords[i+1])
    g_eps_plot_y.append(g_eps_y_vals[i])

ax.plot(x, y_f_mono, 'b-', label='f')
ax.plot(g_eps_plot_x, g_eps_plot_y, 'r--', label=r'g$_\varepsilon$ (fonction en escalier)')

# Plot points a_j, f(a_j) for illustration from page 9
# alpha = f(a), beta = f(b)
alpha_val = f_mono(a)
beta_val = f_mono(b)
ax.axhline(alpha_val, color='grey', linestyle=':', linewidth=0.8, xmax=0.05)
ax.axhline(beta_val, color='grey', linestyle=':', linewidth=0.8, xmax=0.95)
ax.text(a - 0.5, alpha_val, r'$\alpha=f(a)$', va='center', ha='right')
ax.text(b + 0.5, beta_val, r'$\beta=f(b)$', va='center', ha='left')

# Levels for alpha_j
num_levels = int(np.ceil((beta_val - alpha_val) / epsilon_vis))
levels = [alpha_val + i * epsilon_vis for i in range(num_levels + 1)]
for level in levels:
    if level >= alpha_val and level <= beta_val + epsilon_vis:
        ax.axhline(level, color='purple', linestyle=':', linewidth=0.5, alpha=0.5)
        ax.text(a - 0.2, level, r'$\alpha_j$', va='center', ha='right', fontsize=9)

# Mark an x_j
xj_val_idx = np.searchsorted(y_f_mono, f_mono(uniform_x_coords[2]))
xj_val = x[xj_val_idx]
ax.plot(xj_val, f_mono(xj_val), 'go', markersize=5) # No label needed as it's implied by f(x_j)
ax.axvline(xj_val, color='grey', linestyle=':', linewidth=0.8, ymin=0, ymax=(f_mono(xj_val)-ax.get_ylim()[0])/(ax.get_ylim()[1]-ax.get_ylim()[0]))
ax.text(xj_val, ax.get_ylim()[0] - 0.2, '$x_j$', va='top', ha='center')

ax.set_xlim(a - 1, b + 1)
ax.set_ylim(min_val - 1, max_val + 1)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title("Approximation d'une fonction monotone par des fonctions en escalier")
ax.legend(loc='upper left')
ax.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('monotonic_function_approximation.png')
plt.close(fig)