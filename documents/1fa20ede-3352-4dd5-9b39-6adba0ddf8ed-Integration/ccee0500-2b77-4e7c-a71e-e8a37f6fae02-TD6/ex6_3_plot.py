import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(10, 6))

ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.xaxis.set_ticks_position('bottom')
ax.yaxis.set_ticks_position('left')
ax.set_xlabel('x', loc='right')
ax.set_ylabel('y', loc='top', rotation=0)

for n in range(1, 5):
    start = n
    end = n + 1/n**2
    height = n
    ax.add_patch(plt.Rectangle((start, 0), end-start, height, facecolor='skyblue', edgecolor='black', label=f'$u_{n}$' if n == 1 else ""))
    ax.text(start + (end-start)/2, height + 0.1, f'$u_{n}$', ha='center', va='bottom')

ax.set_xlim(0, 5)
ax.set_ylim(0, 5)
ax.set_xticks(np.arange(1, 6))
ax.set_yticks(np.arange(1, 6))
ax.grid(True, linestyle='--', alpha=0.6)
ax.set_title('Représentation des fonctions $u_n(x) = n \\mathbb{1}_{[n, n+1/n^2[}$')

plt.tight_layout()
plt.savefig('ex6_3_plot.png')