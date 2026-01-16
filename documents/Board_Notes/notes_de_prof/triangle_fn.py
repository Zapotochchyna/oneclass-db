import numpy as np
import matplotlib.pyplot as plt

def fn(x, n):
    if 0 <= x <= 1/n:
        return n**2 * x
    elif 1/n < x <= 2/n:
        return 2*n - n**2 * x
    else:
        return 0

n_val = 5
x = np.linspace(0, 1, 500)
y = [fn(val, n_val) for val in x]

fig, ax = plt.subplots(figsize=(6, 5))
ax.plot(x, y, label=f'$f_{n_val}(x)$')
ax.fill_between(x, y, color='lightblue', alpha=0.5)

ax.set_xticks([0, 1/n_val, 2/n_val, 1])
ax.set_xticklabels(['0', '1/n', '2/n', '1'])
ax.set_yticks([0, n_val])
ax.set_yticklabels(['0', 'n'])

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title(f'Fonction $f_n(x)$ pour n={n_val}')
ax.grid(True, linestyle=':')
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.set_ylim(bottom=0)
ax.set_xlim(left=0)

plt.tight_layout()
plt.savefig('triangle_fn.png')