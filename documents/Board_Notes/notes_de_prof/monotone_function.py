import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(8, 4))
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)

# Monotone function f
x = np.linspace(1, 9, 400)
f_x = 0.5 * (x - 1)**0.5 + np.sin(x/5) + 2.0
ax.plot(x, f_x, 'k-', label='$f(x)$')

# Parameters for approximation
alpha = f_x[0]
beta = f_x[-1]
epsilon_val = 0.5
M = int((beta - alpha) / epsilon_val) + 1
alpha_j_levels = [alpha + j * epsilon_val for j in range(M)]

# Approximating step function g_epsilon
x_j_points = []
y_j_levels = []
for j_level in alpha_j_levels:
    # Find x_j such that f(x_j) > j_level and f(x_{j-1}) <= j_level
    # This is a simplified approach, in reality, need to find inf
    idx = np.where(f_x > j_level)[0]
    if len(idx) > 0:
        x_j = x[idx[0]]
        x_j_points.append(x_j)
        y_j_levels.append(j_level)
        # Plot horizontal line for g_epsilon
        if len(x_j_points) > 1:
            ax.plot([x_j_points[-2], x_j_points[-1]], [y_j_levels[-2], y_j_levels[-2]], 'b--')

# Plot the last segment of g_epsilon
if len(x_j_points) > 0:
    ax.plot([x_j_points[-1], x[-1]], [y_j_levels[-1], y_j_levels[-1]], 'b--')

# Mark points (x_j, f(x_j)) for illustration
ax.plot(x[-1], f_x[-1], 'k.', markersize=8) # (b, f(b))
ax.plot(x[0], f_x[0], 'k.', markersize=8) # (a, f(a))

ax.text(x[0], f_x[0] - 0.3, '$\\alpha$', va='top', ha='center')
ax.text(x[-1], f_x[-1] + 0.3, '$\\beta$', va='bottom', ha='center')

# x_j points and vertical lines for illustration of the step function
prev_x = x[0]
for k in range(len(x_j_points)):
    xj = x_j_points[k]
    level = alpha_j_levels[k]
    ax.plot([xj, xj], [0, f_x[np.where(x == xj)[0][0]]], 'k:', lw=0.8) # Dotted line to x-axis
    ax.plot(xj, f_x[np.where(x == xj)[0][0]], 'k.', markersize=5) # Point on f(x)
    ax.text(xj, -0.3, f'$x_{{{k}}}$', va='top', ha='center')

    # Draw steps for the approximating function
    if k == 0:
        ax.plot([x[0], xj], [alpha, alpha], 'b-') # First step level
    else:
        ax.plot([x_j_points[k-1], xj], [alpha_j_levels[k-1], alpha_j_levels[k]], 'b-')
    ax.plot([xj, xj], [alpha_j_levels[k-1], alpha_j_levels[k]], 'b-') # Vertical jump

# Mark (x, f(x)) for x > x_j
ax.plot(x[int(len(x)*0.8)], f_x[int(len(x)*0.8)], 'o', fillstyle='none', edgecolor='red', markersize=8)
ax.text(x[int(len(x)*0.8)]+0.2, f_x[int(len(x)*0.8)]+0.2, '$(x, f(x))$', color='red', va='bottom')
ax.text(x[int(len(x)*0.8)]+0.5, 0.5, 'pour $x > x_j$', color='red', va='center')


ax.set_xlabel('$x$')
ax.set_ylabel('$y$')
ax.set_xticks([1, 9])
ax.set_xticklabels(['$a$', '$b$'])
ax.set_yticks([alpha, beta])
ax.set_yticklabels(['$\\alpha$', '$\\beta$'])

ax.spines['left'].set_visible(True)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.spines['bottom'].set_visible(True)

plt.savefig('monotone_function.png', bbox_inches='tight')
plt.close(fig)