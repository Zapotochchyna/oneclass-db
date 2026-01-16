import matplotlib.pyplot as plt
import numpy as np

def fn(x, n):
    if 0 <= x <= 1/n:
        return n**2 * x
    elif 1/n < x <= 2/n:
        return 2*n - n**2 * x
    else:
        return 0.0

x_vals = np.linspace(0, 1, 500)
n_vals = [2, 4, 8] # Example n values

fig, ax = plt.subplots(figsize=(8, 4))

for n_val in n_vals:
    y_vals = [fn(x, n_val) for x in x_vals]
    ax.plot(x_vals, y_vals, label=f'$f_{{{n_val}}}(x)$')

# Indicate important points for n=8
ax.plot([0, 1/8, 2/8], [0, 8, 0], 'k--', alpha=0.5, label='_nolegend_')
ax.text(1/8, 8, 'n', ha='center', va='bottom')
ax.text(0, -0.5, '0', ha='center', va='top')
ax.text(1/8, -0.5, '1/n', ha='center', va='top')
ax.text(2/8, -0.5, '2/n', ha='center', va='top')
ax.text(1, -0.5, '1', ha='center', va='top')


ax.set_xlabel('$x$')
ax.set_ylabel('$f_n(x)$')
ax.set_title('Suite de fonctions $f_n(x)$ (triangle)')
ax.legend()
ax.grid(True, linestyle=':', alpha=0.7)
ax.set_xlim(-0.1, 1.1)
ax.set_ylim(-1, 10)

plt.tight_layout()
plt.savefig('fn_triangle.png')