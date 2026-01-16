import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(8, 4))

# Define the step function
a = 0
b = 10
subdivision = [0, 2, 3, 5, 6, 8, 10]
heights = [2.5, 1.5, 3, 1, 2, 0.5] # c_j values
x_coords = np.array(subdivision)
y_coords = np.array([0] + heights + [0]) # Pad with 0 for plotting

# Plot the step function
for i in range(len(subdivision) - 1):
    ax.hlines(heights[i], subdivision[i], subdivision[i+1], color='blue', linewidth=2)
    ax.vlines(subdivision[i+1], min(heights[i], heights[i-1] if i > 0 else 0), heights[i], color='blue', linestyle='--', linewidth=1) # vertical lines for steps

# Plot the integral rectangles
for i in range(len(subdivision) - 1):
    rect = plt.Rectangle((subdivision[i], 0), subdivision[i+1] - subdivision[i], heights[i],
                         facecolor='red', alpha=0.3, edgecolor='red', linewidth=1)
    ax.add_patch(rect)
    ax.text(subdivision[i] + (subdivision[i+1] - subdivision[i]) / 2, heights[i] / 2,
            f'R_{i}', color='black', ha='center', va='center')


ax.set_xlim(a - 0.5, b + 0.5)
ax.set_ylim(-0.5, max(heights) + 1)
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title("Intégrale d'une fonction en escalier")

# Add labels for subdivision points
for i, coord in enumerate(subdivision):
    if i == 0:
        ax.text(coord, -0.2, 'a', ha='center', va='top')
    elif i == len(subdivision) - 1:
        ax.text(coord, -0.2, 'b', ha='center', va='top')
    else:
        ax.text(coord, -0.2, f'$a_{i}$', ha='center', va='top')

# Remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')

# Make ticks point inwards
ax.tick_params(axis='x', direction='inout', length=6)
ax.tick_params(axis='y', direction='inout', length=6)

plt.tight_layout()
plt.savefig('step_function_integral.png')
plt.close(fig)