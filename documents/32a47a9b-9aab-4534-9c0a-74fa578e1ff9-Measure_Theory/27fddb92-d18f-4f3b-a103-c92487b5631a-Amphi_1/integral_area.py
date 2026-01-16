import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(8, 4))
ax.axhline(0, color='black', linewidth=0.5)

x = np.array([0, 1.5, 3, 5, 6, 8, 9])
y = np.array([2, -1, 1.5, 1.5, 2.5, -0.5])
labels = ['$a=a_0$', '$a_1$', '$a_2$', '', '', '$a_{N-1}$', '$b=a_N$']

for i in range(len(y)):
    rect_color = 'lightblue' if y[i] > 0 else 'lightcoral'
    rect = patches.Rectangle((x[i], 0), x[i+1]-x[i], y[i], facecolor=rect_color, edgecolor='black')
    ax.add_patch(rect)
    ax.text((x[i]+x[i+1])/2, y[i]/2, f'$R_{i}$', ha='center', va='center', fontsize=12)

ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=12)

ax.set_yticks([])
ax.set_ylim(-2, 3)
ax.set_xlim(-0.5, 9.5)
ax.spines['left'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

ax.set_xlabel(r"$\int_{[a,b]} f = R_0 + R_1 - R_2 + \dots + R_{N-1}$", fontsize=14, labelpad=10)

plt.tight_layout()
plt.savefig('integral_area.png')