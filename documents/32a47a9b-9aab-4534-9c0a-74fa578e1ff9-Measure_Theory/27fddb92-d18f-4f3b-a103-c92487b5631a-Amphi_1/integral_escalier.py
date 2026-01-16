import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

# Data for the step function
x = np.array([0, 1.5, 2.5, 4, 5, 7, 8])
y = np.array([1.5, -0.8, 1.2, 0.5, 1.8, -1.0])

fig, ax = plt.subplots(figsize=(8, 4))
ax.step(x, np.concatenate(([y[0]], y)), where='post', color='blue')

# Draw rectangles and add labels
labels_pos = ['R_0', 'R_2', 'R_3', 'R_4']
labels_neg = ['R_1', 'R_5']
pos_idx = 0
neg_idx = 0

for i in range(len(y)):
    width = x[i+1] - x[i]
    rect = patches.Rectangle((x[i], 0), width, y[i], linewidth=1, edgecolor='black', facecolor='gray', alpha=0.5)
    ax.add_patch(rect)
    if y[i] > 0:
        color = 'green'
        label = labels_pos[pos_idx]
        pos_idx += 1
    else:
        color = 'red'
        label = labels_neg[neg_idx]
        neg_idx += 1
    ax.text(x[i] + width/2, y[i]/2, label, ha='center', va='center', color=color, fontsize=12, weight='bold')

ax.axhline(0, color='black', linewidth=1)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.set_xticks(x)
ax.set_xticklabels([r'$a=a_0$', '$a_1$', '$a_2$', '', '', r'$a_{N-1}$', r'$a_N=b$'])
ax.set_yticks([])

ax.set_title(r"$\int_{[a,b]} f = R_0 - R_1 + R_2 + R_3 + R_4 - R_5$", y=-0.2)
plt.tight_layout()
plt.savefig('integral_escalier.png')