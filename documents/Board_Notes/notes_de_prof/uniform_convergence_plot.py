import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(8, 4))
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)

# Example function f(x)
x = np.linspace(0, 10, 500)
f_x = 2 + np.sin(x/2) * 1.5 + x/10

# Plot f(x)
ax.plot(x, f_x, 'k-', label='$f(x)$')

# Create an example sequence fn(x) that converges to f(x)
# Let's say fn(x) = f(x) + delta_n(x) where delta_n(x) -> 0 uniformly
# For illustration, let delta_n(x) be small oscillations around f(x)
epsilon = 0.5 # Example epsilon for uniform convergence band

# Plot f(x) + epsilon and f(x) - epsilon
ax.plot(x, f_x + epsilon, 'g--', label='$f(x) + \\varepsilon$')
ax.plot(x, f_x - epsilon, 'g--', label='$f(x) - \\varepsilon$')

# Plot an example fn(x) within the epsilon band
fn_x = f_x + 0.3 * np.sin(5*x) # A function fn(x) close to f(x)
ax.plot(x, fn_x, 'r-', alpha=0.7, label='$f_n(x)$')

# Add labels for a, x_1, b
ax.set_xticks([1, 5, 9])
ax.set_xticklabels(['$a$', '$x_1$', '$b$'])
ax.set_yticks([2.5, 3.5])
ax.set_yticklabels(['$c$', '$c_1$']) # Example y-labels, not from original image but helps to illustrate

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Convergence uniforme')
ax.legend()
plt.savefig('uniform_convergence_plot.png', bbox_inches='tight')
plt.close(fig)