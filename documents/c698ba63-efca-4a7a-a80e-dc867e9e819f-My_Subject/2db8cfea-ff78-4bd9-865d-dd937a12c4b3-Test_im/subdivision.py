import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(10, 2))

# Draw the main line
ax.plot([0, 10], [0.5, 0.5], color='black', lw=1.5)

# Points and labels
points = {
    0: r'$a=a_0$',
    1: r'$a_1$',
    2.5: r'$a_2$',
    3.5: r'$a_3$',
    4.5: r'$a_4$',
    7: r'$\dots$',
    8: r'$a_{N-1}$',
    10: r'$a_N=b$'
}

# Add ticks and labels
for pos, label in points.items():
    ax.plot([pos, pos], [0.45, 0.55], color='black', lw=1.5)
    ax.text(pos, 0.25, label, ha='center', fontsize=12)

# Draw the arrow for h
ax.annotate('', xy=(2.5, 0.7), xytext=(3.5, 0.7),
            arrowprops=dict(arrowstyle='<->', color='black', lw=1))
ax.text(3.0, 0.8, r'$h$', ha='center', fontsize=12)

# Clean up the plot
ax.set_xlim(-1, 11)
ax.set_ylim(0, 1.2)
ax.axis('off')

plt.tight_layout()
plt.savefig('subdivision.png', bbox_inches='tight', pad_inches=0.1)