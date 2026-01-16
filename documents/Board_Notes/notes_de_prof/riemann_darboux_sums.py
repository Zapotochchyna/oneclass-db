import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

# Define a function f(x)
def f(x):
    return 1 + np.sin(x) + 0.5 * np.cos(2*x)

a, b = 0, 10
x_dense = np.linspace(a, b, 500)
y_dense = f(x_dense)

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(x_dense, y_dense, 'r-', linewidth=2, label='$f(x)$')

# Subdivision sigma
sigma = np.array([0, 2, 5, 8, 10])
x_tags = np.array([1, 3.5, 6.5, 9]) # Tags for Riemann sum

m_values = []
M_values = []
f_x_values = []

# Calculate m_j, M_j, and f(x_j) for each interval
for i in range(len(sigma) - 1):
    x_start, x_end = sigma[i], sigma[i+1]
    
    # Segment for inf/sup
    segment_x = x_dense[(x_dense >= x_start) & (x_dense < x_end)]
    segment_y = f(segment_x)
    
    m_values.append(np.min(segment_y))
    M_values.append(np.max(segment_y))
    
    # f(x_j) for Riemann sum
    f_x_values.append(f(x_tags[i]))

# Plot Darboux sums (lines only)
for i in range(len(sigma) - 1):
    x_start, x_end = sigma[i], sigma[i+1]
    
    # Lower Darboux
    ax.plot([x_start, x_end], [m_values[i], m_values[i]], 'b--', linewidth=1)
    if i > 0:
        ax.plot([x_start, x_start], [m_values[i-1], m_values[i]], 'b--', linewidth=0.7)

    # Upper Darboux
    ax.plot([x_start, x_end], [M_values[i], M_values[i]], 'g:', linewidth=1)
    if i > 0:
        ax.plot([x_start, x_start], [M_values[i-1], M_values[i]], 'g:', linewidth=0.7)

# Plot Riemann sum rectangles
for i in range(len(sigma) - 1):
    x_start, x_end = sigma[i], sigma[i+1]
    height = f_x_values[i]
    
    rect = patches.Rectangle((x_start, 0), x_end - x_start, height,
                             facecolor='orange', edgecolor='darkorange', alpha=0.5)
    ax.add_patch(rect)
    ax.plot([x_start, x_end], [height, height], 'darkorange', linewidth=1.5, label='_nolegend_')
    ax.plot([x_tags[i], x_tags[i]], [0, height], 'darkorange', linestyle=':', linewidth=0.7, label='_nolegend_')
    ax.plot(x_tags[i], height, 'kx', markersize=5, label='_nolegend_') # Tag point

ax.set_xlabel('$x$')
ax.set_ylabel('$f(x)$')
ax.set_title('Sommes de Darboux et Somme de Riemann')
ax.axhline(0, color='black', linewidth=0.8)
ax.set_ylim(min(0, np.min(y_dense) - 0.5), np.max(y_dense) + 0.5)

# Create custom legends to show only relevant elements once
legend_elements = [
    plt.Line2D([0], [0], color='r', lw=2, label='$f(x)$'),
    plt.Line2D([0], [0], color='b', linestyle='--', lw=1, label='$D_-(f,\\sigma)$'),
    plt.Line2D([0], [0], color='g', linestyle=':', lw=1, label='$D_+(f,\\sigma)$'),
    patches.Patch(facecolor='orange', edgecolor='darkorange', alpha=0.5, label='$\\mathcal{R}(f,\\sigma,x)$')
]
ax.legend(handles=legend_elements)

plt.tight_layout()
plt.savefig('riemann_darboux_sums.png')