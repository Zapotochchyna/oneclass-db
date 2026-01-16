import matplotlib.pyplot as plt
import numpy as np

# Define the interval [a, b]
a = 0
b = 5

# Define a subdivision
subdivision_points = np.array([0, 1, 2.5, 3, 4.5, 5])
c_values = np.array([1.5, -0.8, 2.0, -1.2, 0.5]) # Heights for each interval

fig, ax = plt.subplots(figsize=(8, 4))

# Plot the step function and rectangles
for i in range(len(subdivision_points) - 1):
    x_start = subdivision_points[i]
    x_end = subdivision_points[i+1]
    height = c_values[i]

    # Plot the horizontal line segment for the step
    ax.plot([x_start, x_end], [height, height], color='blue', linestyle='-', linewidth=2)
    
    # Plot vertical lines at the start of the interval (except for a_0)
    if i > 0:
        ax.plot([x_start, x_start], [c_values[i-1], height], color='blue', linestyle='--', linewidth=1)

    # Plot the rectangle for the integral visualization
    rect = plt.Rectangle((x_start, 0), x_end - x_start, height,
                         facecolor='lightblue' if height >= 0 else 'lightcoral',
                         edgecolor='blue', alpha=0.6)
    ax.add_patch(rect)
    
    # Label the area
    ax.text((x_start + x_end) / 2, height / 2, f'R_{i}', ha='center', va='center', color='black')

# Plot vertical line at b for visual completion
ax.plot([b,b], [0, c_values[-1]], color='blue', linestyle='--', linewidth=1)

# X-axis labels for subdivision points
for i, pt in enumerate(subdivision_points):
    ax.text(pt, -0.2, f'$a_{i}$', ha='center', va='top')

ax.set_xlabel('$x$')
ax.set_ylabel('$f(x)$')
ax.set_title("Intégrale de Riemann d'une fonction en escalier")
ax.grid(True, linestyle=':', alpha=0.7)
ax.axhline(0, color='black', linewidth=0.8) # X-axis
ax.axvline(a, color='black', linewidth=0.8) # Y-axis
ax.set_xlim(a - 0.5, b + 0.5)
min_y = min(0, np.min(c_values)) - 0.5
max_y = max(0, np.max(c_values)) + 0.5
ax.set_ylim(min_y, max_y)

# Add integral formula at the bottom
ax.text(0.5, -0.4, r"$\int_{[a,b]} f = R_0 + R_1 + R_2 + R_3 + R_4$",
        transform=ax.transAxes, ha='center', va='top', fontsize=12)

plt.tight_layout()
plt.savefig('integral_step_function.png')