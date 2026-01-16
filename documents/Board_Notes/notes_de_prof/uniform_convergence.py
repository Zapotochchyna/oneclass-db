import numpy as np
import matplotlib.pyplot as plt

# Define the target function f(x)
def f(x):
    return np.sin(x) + 0.1 * x**2

# Define an approximating function fn(x)
def fn(x, n):
    return f(x) + np.sin(n * x) / (n + 1)

x = np.linspace(0, 2 * np.pi, 400)
y_f = f(x)

# Epsilon for the tube
epsilon = 0.3
y_upper = y_f + epsilon
y_lower = y_f - epsilon

fig, ax = plt.subplots(figsize=(8, 5))

# Plot f(x)
ax.plot(x, y_f, 'r-', lw=2, label='f(x)')

# Plot the epsilon tube
ax.plot(x, y_upper, 'g--', lw=1, label=r'$f(x) + \epsilon$')
ax.plot(x, y_lower, 'g--', lw=1, label=r'$f(x) - \epsilon$')
ax.fill_between(x, y_lower, y_upper, color='green', alpha=0.1)

# Plot an example fn(x) that lies within the tube
y_fn = fn(x, 10) # n=10 is large enough
ax.plot(x, y_fn, 'b-', label=r'$f_n(x)$ for large n')

# Formatting
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Convergence Uniforme')
ax.legend()
ax.grid(True, linestyle=':')
ax.set_ylim(-1.5, 3.5)
ax.set_xticks([0, np.pi, 2*np.pi])
ax.set_xticklabels(['a', r'$x_1$', 'b'])

plt.tight_layout()
plt.savefig('uniform_convergence.png')