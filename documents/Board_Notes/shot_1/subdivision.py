import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(10, 2))

points = [0, 1.5, 3, 4, 5.5, 8.5, 10]
point_labels = [r'$a=a_0$', r'$a_1$', r'$a_2$', r'$a_3$', r'$a_4$', r'$a_{N-1}$', r'$a_N=b$']

ax.plot([points[0], points[-1]], [0, 0], 'k-', lw=1.5)

for i, p in enumerate(points):
    ax.plot([p, p], [-0.05, 0.05], 'k-', lw=1.5)
    ax.text(p, -0.25, point_labels[i], fontsize=12, ha='center', va='top')

ax.text((points[4] + points[5])/2, 0, r'$\dots$', fontsize=20, ha='center', va='center')

x1, x2 = points[2], points[3]
y_arrow = 0.2
ax.annotate('', xy=(x1, y_arrow), xytext=(x2, y_arrow),
            arrowprops=dict(arrowstyle='<->', color='black'))
ax.text((x1 + x2) / 2, y_arrow + 0.05, 'h', fontsize=14, ha='center', va='bottom')

ax.set_xlim(-1, 11)
ax.set_ylim(-0.5, 0.5)
ax.axis('off')

plt.tight_layout()
plt.savefig('subdivision.png', bbox_inches='tight')