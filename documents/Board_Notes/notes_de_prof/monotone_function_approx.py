import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

# Define the interval [a, b]
a = 0
b = 10

# Define a monotone increasing function f(x)
f = lambda x: np.log(x + 1) + 0.5 * x

x_vals = np.linspace(a, b, 500)
y_vals = f(x_vals)

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(x_vals, y_vals, 'r-', linewidth=2, label='$f(x)$ (monotone croissante)')

# Parameters for step function approximation
alpha = f(a)
beta = f(b)
epsilon = 1.0 # Step size for y-values

M = int(np.floor((beta - alpha) / epsilon)) + 1
alpha_j_values = [alpha + j * epsilon for j in range(M + 1)]

eta_j_values = []
for alpha_j in alpha_j_values:
    # Find eta_j = sup {x in [a,b] | f(x) > alpha_j}
    # This requires finding x where f(x) = alpha_j (inverse function)
    # For a general increasing function, we can use interpolation or root finding
    # Here, we'll approximate by finding the first x_val such that f(x_val) > alpha_j
    
    # Handle values outside the range of f(x_vals)
    if alpha_j <= np.min(y_vals):
        eta_j_values.append(a)
    elif alpha_j >= np.max(y_vals):
        eta_j_values.append(b)
    else:
        idx = np.searchsorted(y_vals, alpha_j, side='right')
        if idx >= len(x_vals):
            eta_j_values.append(b)
        else:
            eta_j_values.append(x_vals[idx])

# Create the step function g_epsilon(x)
g_epsilon_x = []
g_epsilon_y = []

# Ensure eta_j_values are unique and sorted, or handle duplicates carefully
eta_j_values = sorted(list(set(eta_j_values)))

for j in range(len(alpha_j_values)):
    current_alpha_j = alpha_j_values[j]
    if j < len(eta_j_values) - 1: # For intervals [eta_j, eta_{j+1}[
        x_start = eta_j_values[j]
        x_end = eta_j_values[j+1]
        
        # Determine the value g_epsilon takes in this interval
        # If x in [eta_j, eta_{j+1}[, then alpha_j <= f(x) < alpha_{j+1}
        # g_epsilon(x) = alpha_j (lower bound of f(x) in the band)
        val = alpha_j_values[j]
        
        g_epsilon_x.extend([x_start, x_end])
        g_epsilon_y.extend([val, val])

        # Plot vertical steps
        if j > 0:
            ax.plot([x_start, x_start], [alpha_j_values[j-1], val], 'k--', linewidth=1)

# Plotting the step function:
# We need to ensure the x values are properly paired with y values
# Let's rebuild the step function by finding the correct y_value for each segment
step_x = []
step_y = []

for i in range(len(eta_j_values) - 1):
    x_start = eta_j_values[i]
    x_end = eta_j_values[i+1]
    
    # The value of the step function is alpha_j if f(x) > alpha_j defines eta_j
    # More precisely, for x in [eta_j, eta_{j+1}[, g_epsilon(x) = alpha_j
    # Find which alpha_j corresponds to this eta_j
    
    # We define g_epsilon(x) = alpha_j such that eta_j is the largest x for which f(x) <= alpha_j
    # So for x in [eta_j_val, eta_{j+1}_val[, the value is alpha_j_val corresponding to eta_j_val
    
    # A simpler way: Iterate through the alpha_j_values and plot the corresponding step
    if i < M: # Ensure we don't go out of bounds for alpha_j_values
        step_x.extend([x_start, x_end])
        step_y.extend([alpha_j_values[i], alpha_j_values[i]])
        if i < len(eta_j_values) - 2: # Vertical lines between steps
            ax.plot([x_end, x_end], [alpha_j_values[i], alpha_j_values[i+1]], 'k:', linewidth=1)

ax.plot(step_x, step_y, 'b-', linewidth=1.5, drawstyle='steps-post', label='$g_\\epsilon(x)$ (fonction en escalier)')

# Label alpha, beta, epsilon
ax.text(a - 0.5, alpha, r'$\alpha$', va='center', ha='right', fontsize=12)
ax.text(b + 0.5, beta, r'$\beta$', va='center', ha='left', fontsize=12)
ax.axhline(alpha, color='grey', linestyle='--', linewidth=0.7)
ax.axhline(beta, color='grey', linestyle='--', linewidth=0.7)

# Example epsilon levels
for j in range(1, M):
    ax.axhline(alpha_j_values[j], color='grey', linestyle=':', linewidth=0.7)
    ax.text(ax.get_xlim()[0], alpha_j_values[j], f'$\\alpha_{{{j}}}$', va='center', ha='right', fontsize=10)

# Example eta_j values
for j, val in enumerate(eta_j_values):
    if j > 0 and j < len(eta_j_values)-1:
        ax.axvline(val, color='grey', linestyle=':', linewidth=0.7)
        ax.text(val, ax.get_ylim()[0], f'$\\eta_{{{j}}}$', va='top', ha='center', fontsize=10)

ax.set_xlabel('$x$')
ax.set_ylabel('$f(x)$')
ax.set_title('Approximation d\'une fonction monotone par une fonction en escalier')
ax.legend()
ax.grid(True, linestyle=':', alpha=0.7)
ax.set_xlim(a - 0.5, b + 0.5)
ax.set_ylim(alpha - epsilon, beta + epsilon)

plt.tight_layout()
plt.savefig('monotone_function_approx.png')