import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(8, 4))

# Define the function
f = lambda t: 1.5 * np.sin(t / 2) + 2.5 + 0.1 * t
a = 0
b = 10
x_smooth = np.linspace(a, b, 500)
y_smooth = f(x_smooth)

# Define subdivision
subdivision = [0, 2, 4, 6, 8, 10]
# x_j points for Riemann sum (e.g., midpoints)
x_j_points = [(subdivision[i] + subdivision[i+1]) / 2 for i in range(len(subdivision) - 1)]

# Calculate Darboux sums
lower_sum = 0
upper_sum = 0
riemann_sum = 0

for i in range(len(subdivision) - 1):
    interval_start = subdivision[i]
    interval_end = subdivision[i+1]
    width = interval_end - interval_start

    # Get function values in the interval
    x_interval = np.linspace(interval_start, interval_end, 100)
    y_interval = f(x_interval)

    m_j = np.min(y_interval)
    M_j = np.max(y_interval)

    lower_sum += m_j * width
    upper_sum += M_j * width
    riemann_sum += f(x_j_points[i]) * width

    # Plot lower sum rectangle
    rect_lower = plt.Rectangle((interval_start, 0), width, m_j,
                               facecolor='green', alpha=0.2, edgecolor='green', linewidth=0.5)
    ax.add_patch(rect_lower)
    ax.hlines(m_j, interval_start, interval_end, color='green', linestyle='-', linewidth=1.5)

    # Plot upper sum rectangle
    rect_upper = plt.Rectangle((interval_start, 0), width, M_j,
                               facecolor='blue', alpha=0.1, edgecolor='blue', linewidth=0.5)
    ax.add_patch(rect_upper)
    ax.hlines(M_j, interval_start, interval_end, color='blue', linestyle='-', linewidth=1.5)

    # Plot Riemann sum point and line
    ax.plot(x_j_points[i], f(x_j_points[i]), 'ro', markersize=4)
    ax.vlines(x_j_points[i], 0, f(x_j_points[i]), color='red', linestyle=':', linewidth=0.8)
    # Riemann sum rectangle (represented by line for clarity over Darboux boxes)
    ax.hlines(f(x_j_points[i]), interval_start, interval_end, color='red', linestyle='--', linewidth=1.0)


# Plot the function
ax.plot(x_smooth, y_smooth, 'k-', linewidth=1.5, label='f(x)')

ax.set_xlim(a - 0.5, b + 0.5)
ax.set_ylim(-0.5, max(y_smooth) + 1)
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title("Sommes de Darboux et de Riemann")

# Add subdivision labels
for i, coord in enumerate(subdivision):
    ax.text(coord, -0.2, f'$a_{i}$', ha='center', va='top')

# Legend
ax.text(a + (b-a)*0.6, max(y_smooth)*0.8, r'$D_-(f,\sigma) \leq \mathscr{R}(f,\sigma,x) \leq D_+(f,\sigma)$',
        bbox=dict(facecolor='white', alpha=0.8, edgecolor='none'), fontsize=12)

plt.tight_layout()
plt.savefig('darboux_riemann_sums.png')
plt.close(fig)