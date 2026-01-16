import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(8, 4))

def fn(x, n):
    if n == 0:
        return np.zeros_like(x)
    val = np.zeros_like(x, dtype=float)
    mask1 = (x >= 0) & (x < 1/n)
    mask2 = (x >= 1/n) & (x <= 2/n)
    val[mask1] = n**2 * x[mask1]
    val[mask2] = -n**2 * (x[mask2] - 2/n)
    return val

x_vals = np.linspace(0, 1, 500)

# Plot for n=2, n=4, n=8
for n_val in [2, 4, 8]:
    y_vals = fn(x_vals, n_val)
    ax.plot(x_vals, y_vals, label=f'$f_{n_val}(x)$')
    # Add labels for 1/n and 2/n
    ax.vlines(1/n_val, 0, n_val, color='gray', linestyle=':', alpha=0.6)
    ax.vlines(2/n_val, 0, 0, color='gray', linestyle=':', alpha=0.6)
    ax.text(1/n_val, -0.5, f'$1/{n_val}$', ha='center', va='top')
    ax.text(2/n_val, -0.5, f'$2/{n_val}$', ha='center', va='top')
    ax.text(1.5/n_val, n_val/2, f'max={n_val}', ha='center', va='center')


ax.set_xlim(-0.1, 1.1)
ax.set_ylim(-1, 10) # Adjust based on n values (max n is 8, so max height is 8)
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title("Suite de fonctions $f_n(x)$")
ax.legend()
ax.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('fn_sequence.png')
plt.close(fig)