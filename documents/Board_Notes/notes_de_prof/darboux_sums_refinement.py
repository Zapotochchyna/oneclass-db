import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

# Define a function f(x) for illustration
def f(x):
    return 1 + np.sin(x) + 0.5 * np.cos(2*x)

a, b = 0, 10
x_dense = np.linspace(a, b, 500)
y_dense = f(x_dense)

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(x_dense, y_dense, 'r-', linewidth=2, label='$f(x)$')

# Original subdivision sigma
sigma = np.array([0, 2, 5, 8, 10])
m_sigma = []
M_sigma = []

# Calculate m_j and M_j for sigma
for i in range(len(sigma) - 1):
    x_start, x_end = sigma[i], sigma[i+1]
    segment_x = x_dense[(x_dense >= x_start) & (x_dense < x_end)]
    segment_y = f(segment_x)
    
    if len(segment_y) > 0:
        m_sigma.append(np.min(segment_y))
        M_sigma.append(np.max(segment_y))
    else:
        m_sigma.append(0) # Should not happen with dense x_dense
        M_sigma.append(0)

# Plot D_-(f, sigma)
for i in range(len(sigma) - 1):
    x_start, x_end = sigma[i], sigma[i+1]
    height = m_sigma[i]
    rect = patches.Rectangle((x_start, 0), x_end - x_start, height,
                             facecolor='lightblue', edgecolor='blue', alpha=0.4, linestyle='--')
    ax.add_patch(rect)
    ax.plot([x_start, x_end], [height, height], 'b--', linewidth=1)
    if i > 0:
        ax.plot([x_start, x_start], [m_sigma[i-1], height], 'b--', linewidth=0.7)
ax.plot([sigma[-1], sigma[-1]], [0, m_sigma[-1]], 'b--', linewidth=0.7)


# Plot D_+(f, sigma)
for i in range(len(sigma) - 1):
    x_start, x_end = sigma[i], sigma[i+1]
    height = M_sigma[i]
    rect = patches.Rectangle((x_start, height), x_end - x_start, 0,
                             facecolor='lightgreen', edgecolor='green', alpha=0.4, linestyle=':')
    #ax.add_patch(rect) # No actual rectangle, just lines
    ax.plot([x_start, x_end], [height, height], 'g:', linewidth=1)
    if i > 0:
        ax.plot([x_start, x_start], [M_sigma[i-1], height], 'g:', linewidth=0.7)
ax.plot([sigma[-1], sigma[-1]], [0, M_sigma[-1]], 'g:', linewidth=0.7)


# Refined subdivision tau
tau = np.array([0, 1, 2, 3.5, 5, 6.5, 8, 9, 10]) # Adding points at 1, 3.5, 6.5, 9
m_tau = []
M_tau = []

# Calculate m_j and M_j for tau
for i in range(len(tau) - 1):
    x_start, x_end = tau[i], tau[i+1]
    segment_x = x_dense[(x_dense >= x_start) & (x_dense < x_end)]
    segment_y = f(segment_x)
    
    if len(segment_y) > 0:
        m_tau.append(np.min(segment_y))
        M_tau.append(np.max(segment_y))
    else:
        m_tau.append(0)
        M_tau.append(0)

# Plot D_-(f, tau)
for i in range(len(tau) - 1):
    x_start, x_end = tau[i], tau[i+1]
    height = m_tau[i]
    ax.plot([x_start, x_end], [height, height], 'b-', linewidth=1.5, alpha=0.8)
    if i > 0:
        ax.plot([x_start, x_start], [m_tau[i-1], height], 'b-', linewidth=1.5, alpha=0.8)
ax.plot([tau[-1], tau[-1]], [0, m_tau[-1]], 'b-', linewidth=1.5, alpha=0.8)

# Plot D_+(f, tau)
for i in range(len(tau) - 1):
    x_start, x_end = tau[i], tau[i+1]
    height = M_tau[i]
    ax.plot([x_start, x_end], [height, height], 'g-', linewidth=1.5, alpha=0.8)
    if i > 0:
        ax.plot([x_start, x_start], [M_tau[i-1], height], 'g-', linewidth=1.5, alpha=0.8)
ax.plot([tau[-1], tau[-1]], [0, M_tau[-1]], 'g-', linewidth=1.5, alpha=0.8)

ax.set_xlabel('$x$')
ax.set_ylabel('$f(x)$')
ax.set_title('Sommes de Darboux avec subdivision raffinée')
ax.axhline(0, color='black', linewidth=0.8)
ax.set_ylim(min(0, np.min(y_dense) - 0.5), np.max(y_dense) + 0.5)
ax.legend([ax.lines[0], ax.lines[1], ax.lines[2], ax.lines[3], ax.lines[4]],
          ['$f(x)$', '$D_-(f,\\sigma)$ (lines)', '$D_+(f,\\sigma)$ (lines)',
           '$D_-(f,\\tau)$ (lines, $\\tau$ plus fine)', '$D_+(f,\\tau)$ (lines, $\\tau$ plus fine)'])

plt.tight_layout()
plt.savefig('darboux_sums_refinement.png')