import matplotlib.pyplot as plt
import numpy as np

def fn(x, n):
    if 0 <= x <= 1/n:
        return n**2 * x
    elif 1/n < x <= 2/n:
        return -n**2 * (x - 2/n)
    else:
        return 0

n = 5
x = np.linspace(0, 1, 400)
y = np.array([fn(val, n) for val in x])

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(x, y, label=f'n={n}')
ax.fill_between(x, y, alpha=0.3)

ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)

ax.set_xticks([0, 1/n, 2/n, 1])
ax.set_xticklabels(['0', '1/n', '2/n', '1'])
ax.set_yticks([0, n])
ax.set_yticklabels(['0', 'n'])

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title(r'Graphe de $f_n(x)$')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('tent_function.png')