import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(8, 4))
ax.set_xlim(0, 10)
ax.set_ylim(0, 4)
ax.set_yticks([])
ax.set_xticks([])

# Base line
ax.plot([1, 9], [0, 0], 'k-')

# Subdivision points
a_vals = [1, 3, 5, 7, 9]
c_vals = [2.5, 1.5, 3.0, 2.0] # Heights for each interval

# Plot the step function and shaded rectangles
for i in range(len(a_vals) - 1):
    start_x = a_vals[i]
    end_x = a_vals[i+1]
    height = c_vals[i]
    ax.plot([start_x, end_x], [height, height], 'b-')
    ax.plot([end_x, end_x], [0, height], 'b:') # Vertical dashed line
    ax.add_patch(patches.Rectangle((start_x, 0), end_x - start_x, height,
                                   edgecolor='blue', facecolor='blue', alpha=0.3))
    ax.text((start_x + end_x) / 2, -0.2, f'$R_{i}$', ha='center', va='top')
    ax.text((start_x + end_x) / 2, height + 0.2, f'$c_{i}$', ha='center', va='bottom')

# Labels for subdivision points
ax.text(1, -0.2, '$a_0$', ha='center', va='top')
ax.text(3, -0.2, '$a_1$', ha='center', va='top')
ax.text(5, -0.2, '$a_2$', ha='center', va='top')
ax.text(7, -0.2, '$a_3$', ha='center', va='top')
ax.text(9, -0.2, '$a_4=b$', ha='center', va='top')

ax.set_title('Intégrale de Riemann d\'une fonction en escalier')
plt.savefig('riemann_integral_step_function.png', bbox_inches='tight')
plt.close(fig)