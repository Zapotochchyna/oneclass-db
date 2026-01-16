import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(10, 2))

# Use a black line for the bottom spine and hide others
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(1.5)
ax.spines['bottom'].set_position('center')

# Hide all ticks and labels
ax.tick_params(left=False, labelleft=False, bottom=False, labelbottom=False)

ax.set_ylim(-1, 1)
ax.set_xlim(-0.5, 9.5)

# Points and their labels
points = {
    0: r'$a=a_0$',
    1: r'$a_1$',
    2: r'$a_2$',
    3: r'$a_3$',
    4: r'$a_4$',
    6: r'$\dots$',
    8: r'$a_{N-1}$',
    9: r'$a_N=b$'
}

for x, label in points.items():
    # Draw ticks
    ax.plot([x, x], [-0.08, 0.08], color='black', lw=1.5)
    # Add labels below the ticks
    ax.text(x, -0.15, label, ha='center', va='top', fontsize=14)

# Draw the double-headed arrow for 'h'
ax.annotate('', xy=(2, 0.3), xytext=(3, 0.3),
            arrowprops=dict(arrowstyle='<->', color='black', lw=1))
ax.text(2.5, 0.35, r'$h$', ha='center', va='bottom', fontsize=14)

# Make background transparent
fig.patch.set_alpha(0)
ax.patch.set_alpha(0)

plt.savefig('subdivision_diagram.png', bbox_inches='tight', pad_inches=0.1, transparent=True)