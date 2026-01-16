import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(6, 4))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1.2)

# Define fn(x)
def fn(x_val, n):
    if 0 <= x_val < 1/n:
        return n**2 * x_val
    elif 1/n <= x_val < 2/n:
        return -n**2 * (x_val - 2/n)
    else:
        return 0.0

x = np.linspace(0, 1, 500)

# Plot for a few n values
n_vals = [2, 4, 8]
for n_val in n_vals:
    y = [fn(xi, n_val) for xi in x]
    ax.plot(x, y, label=f'$f_{n_val}(x)$')

# Labels for the base points for a generic n
ax.plot([0, 1/n_vals[0]], [0, n_vals[0]], 'b--') # Just for illustration, not actual function
ax.plot([1/n_vals[0], 2/n_vals[0]], [n_vals[0], 0], 'b--') # Just for illustration, not actual function

# General labels for 1/n and 2/n
ax.text(0, -0.1, '$0$', ha='center', va='top')
ax.text(1/n_vals[0], -0.1, '$1/n$', ha='center', va='top')
ax.text(2/n_vals[0], -0.1, '$2/n$', ha='center', va='top')
ax.text(1, -0.1, '$1$', ha='center', va='top')

ax.set_xticks([0, 1/n_vals[0], 2/n_vals[0], 1])
ax.set_xticklabels(['0', '$1/n$', '$2/n$', '1'])
ax.set_yticks([0, n_vals[0]])
ax.set_yticklabels(['0', '$n$'])

ax.set_title('Suite de fonctions triangulaires $f_n(x)$')
ax.legend()
plt.savefig('triangular_function_sequence.png', bbox_inches='tight')
plt.close(fig)