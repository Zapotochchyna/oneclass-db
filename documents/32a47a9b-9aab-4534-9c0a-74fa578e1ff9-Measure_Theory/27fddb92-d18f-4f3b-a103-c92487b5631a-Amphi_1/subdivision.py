import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(8, 2))
ax.plot([0, 10], [0, 0], 'k-')

points = [0, 1.5, 3, 4, 5, 8.5, 10]
labels = [r'$a=a_0$', r'$a_1$', r'$a_2$', r'$a_3$', r'$a_4$', r'$a_{N-1}$', r'$a_N=b$']
ax.set_yticks([])
ax.set_xticks(points)
ax.set_xticklabels(labels, fontsize=12)

# Annotate h
ax.annotate('', xy=(4, 0.2), xytext=(5, 0.2),
            arrowprops=dict(arrowstyle='<->', color='black'))
ax.text(4.5, 0.25, 'h', horizontalalignment='center', fontsize=12)

ax.spines['left'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.spines['bottom'].set_position('center')

ax.tick_params(axis='x', length=10, direction='in')
ax.tick_params(axis='y', length=0)
ax.set_ylim(-1, 1)
plt.tight_layout()
plt.savefig('subdivision.png')