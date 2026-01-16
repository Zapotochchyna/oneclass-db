import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**2

a, b = 0, 2
alpha = f(a)
beta = f(b)
epsilon = 0.8
N = int((beta - alpha) / epsilon) + 1

alpha_j = [alpha + j * epsilon for j in range(N + 1)]

x = np.linspace(a, b, 400)
y = f(x)

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(x, y, 'b-', label='f(x) (croissante)')

# Step function approximation
x_j = []
for val in alpha_j:
    try:
        x_j.append(np.sqrt(val))
    except ValueError:
        pass

x_j = [a] + [x for x in x_j if a <= x <= b] + [b]
x_j = sorted(list(set(x_j)))


for i in range(len(x_j) - 1):
    y_step = f(x_j[i])
    ax.plot([x_j[i], x_j[i+1]], [y_step, y_step], 'r-')
    ax.plot(x_j[i], y_step, 'ro', markerfacecolor='white')
    ax.plot(x_j[i+1], y_step, 'ro', markerfacecolor='white')

# Add threshold lines
for i, val in enumerate(alpha_j):
    if val <= beta:
        ax.axhline(y=val, color='gray', linestyle='--', xmax=(np.sqrt(val)/b if val>=0 else 0))
        ax.text(-0.2, val, f'$\\alpha_{i}$', va='center', ha='right')

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Approximation d\'une fonction monotone')
ax.set_xlim(a-0.3, b)
ax.set_ylim(alpha, beta+0.5)
ax.set_xticks([a, b])
ax.set_xticklabels(['a', 'b'])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

plt.tight_layout()
plt.savefig('monotone_approx.png')