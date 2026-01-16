import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(6, 5))
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)

# Monotone increasing function (example)
x_vals = np.linspace(0, 10, 500)
f_x = 0.5 + 0.3 * x_vals + 0.5 * np.sin(x_vals/2) # Not strictly increasing everywhere, but generally
f_x = np.cumsum(np.abs(np.diff(f_x))) # Ensure strictly increasing
f_x = f_x / f_x[-1] * 4 + 0.5 # Scale to desired range
x_vals = np.linspace(0, 10, len(f_x))

ax.plot(x_vals, f_x, 'k-', label='$f(x)$')

# Plot f(a) and f(b)
alpha = f_x[0]
beta = f_x[-1]
ax.plot([x_vals[0], x_vals[0]], [0, alpha], 'k:')
ax.plot([x_vals[-1], x_vals[-1]], [0, beta], 'k:')
ax.text(x_vals[0], alpha, '$f(a)$', ha='right', va='center')
ax.text(x_vals[-1], beta, '$f(b)$', ha='left', va='center')


# Epsilon band (vertical)
epsilon = 0.5
ax.axhline(alpha, color='r', linestyle=':', xmin=0.1, xmax=0.9)
ax.axhline(beta, color='r', linestyle=':', xmin=0.1, xmax=0.9)
ax.text(0.5, alpha, '$\\alpha$', va='center')
ax.text(0.5, beta, '$\\beta$', va='center')

# Example subdivision for step function approximation
N = 5
y_steps = np.linspace(alpha, beta, N + 1)
x_j = []
for y in y_steps:
    # Find x where f(x) is close to y
    idx = np.abs(f_x - y).argmin()
    x_j.append(x_vals[idx])

x_j = np.unique(x_j) # Ensure unique and sorted
x_j = x_j[1:-1] # Remove a and b if present

# Draw step function using these x_j
step_x = [x_vals[0]]
step_y = [alpha]
for i in range(len(x_j)):
    step_x.append(x_j[i])
    step_y.append(f_x[np.abs(x_vals - x_j[i]).argmin()])
    step_x.append(x_j[i])
    step_y.append(f_x[np.abs(x_vals - x_j[i]).argmin()])
step_x.append(x_vals[-1])
step_y.append(beta)

ax.step(x_vals, f_x, where='post', color='k') # Original function
ax.set_xticks([x_vals[0], x_vals[-1]])
ax.set_xticklabels(['a', 'b'])
ax.set_yticks([f_x[0], f_x[-1]])
ax.set_yticklabels(['$\\alpha$', '$\\beta$'])

# Recreate the staircase graph directly from the notes on page 9
ax.clear()
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)
ax.set_yticks([])
ax.set_xticks([])

x_points = [1, 3, 5, 7, 9]
y_points = [1, 2, 3, 4]

# Plot the monotone function (smoothed example)
x_dense = np.linspace(x_points[0], x_points[-1], 200)
f_monotone = lambda x: (x - x_points[0]) / (x_points[-1] - x_points[0]) * (y_points[-1] - y_points[0]) + y_points[0] + 0.5*np.sin(x/1.5)
ax.plot(x_dense, f_monotone(x_dense), 'k-', label='$f(x)$')

# Plot the step function
step_y_vals = [f_monotone(x) for x in x_points[:-1]]
for i in range(len(x_points) - 1):
    ax.plot([x_points[i], x_points[i+1]], [step_y_vals[i], step_y_vals[i]], 'r-')
    ax.plot([x_points[i+1], x_points[i+1]], [step_y_vals[i], step_y_vals[i+1] if i+1 < len(step_y_vals) else step_y_vals[i]], 'r:') # Vertical segment

# Labels
ax.text(x_points[0], -0.2, '$a$', ha='center', va='top')
ax.text(x_points[-1], -0.2, '$b$', ha='center', va='top')

# Horizontal lines for alpha_j
ax.axhline(y_points[0], color='gray', linestyle='--')
ax.axhline(y_points[1], color='gray', linestyle='--')
ax.axhline(y_points[2], color='gray', linestyle='--')
ax.axhline(y_points[3], color='gray', linestyle='--')

# Vertical lines for x_j
ax.plot([x_points[1], x_points[1]], [0, y_points[1]], 'gray', linestyle='--')
ax.plot([x_points[2], x_points[2]], [0, y_points[2]], 'gray', linestyle='--')
ax.plot([x_points[3], x_points[3]], [0, y_points[3]], 'gray', linestyle='--')

ax.text(0.5, y_points[0], '$\\alpha_j$', va='center')
ax.text(0.5, y_points[1], '$\\varepsilon$', va='center')
ax.text(x_points[1], 4.5, '$(x, f(x))$', ha='left', va='center')
ax.text(x_points[1]+0.5, 4.2, 'pour $x>x_j$', ha='left', va='center')

plt.savefig('monotone_function_step_approx.png', bbox_inches='tight')
plt.close(fig)