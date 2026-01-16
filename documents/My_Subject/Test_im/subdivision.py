import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(10, 1.5))

# Draw the main line
ax.plot([0, 10], [0, 0], 'k-', lw=1.5)

# Define points and labels
points = np.array([0, 1.5, 3, 4, 5, 8, 10])
labels = ['$a=a_0$', '$a_1$', '$a_2$', '$a_3$', '$a_4$', r'$\dots$', '$a_{N-1}$', '$a_N=b$']
tick_points = [0, 1.5, 3, 4, 5, 7.5, 8.5, 10]
text_points = [0, 1.5, 3, 4, 5, 6.75, 8, 10]
text_labels = ['$a=a_0$', '$a_1$', '$a_2$', '$a_3$', '$a_4$', r'$\dots$', '$a_{N-1}$', '$a_N=b$']


# Draw ticks and labels
ax.plot(tick_points, np.zeros_like(tick_points), 'k|', ms=10, mew=1.5)
for p, l in zip(text_points, text_labels):
    ax.text(p, -0.1, l, ha='center', va='top', fontsize=12)

# Draw the 'h' arrow
ax.annotate('', xy=(3, 0.1), xytext=(4, 0.1), arrowprops=dict(arrowstyle='<->', color='black'))
ax.text(3.5, 0.15, '$h$', ha='center', va='bottom', fontsize=14)

# Clean up the plot
ax.set_xlim(-0.5, 10.5)
ax.set_ylim(-0.5, 0.5)
ax.axis('off')
plt.savefig('subdivision.png', bbox_inches='tight', pad_inches=0.1, dpi=300)