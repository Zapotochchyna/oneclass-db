import matplotlib.pyplot as plt
import numpy as np

# Monotone function
x = np.linspace(0, 10, 200)
f_x = np.sqrt(x) + 0.1*x
a, b = 0, 10
alpha, beta = np.sqrt(a) + 0.1*a, np.sqrt(b) + 0.1*b

# Step function approximation
epsilon = 0.8
N = int((beta - alpha) / epsilon) + 1
alpha_j = np.linspace(alpha, beta, N+1)

x_j = []
for val in alpha_j:
    idx = np.where(f_x > val)[0]
    if len(idx) > 0:
        x_j.append(x[idx[0]])
    else:
        x_j.append(b)
x_j = sorted(list(set(x_j)))
x_j[0] = a # Ensure starts at a
if x_j[-1] < b:
    x_j.append(b)
    
y_j = [alpha_j[i] for i in range(len(x_j)-1)]


fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(x, f_x, 'r-', label=r'$f(x)$ (croissante)')
ax.step(x_j, np.concatenate(([y_j[0]], y_j)), where='post', label=r'$g_\epsilon(x)$ (en escalier)')

# Plotting horizontal levels and vertical lines
for i in range(len(alpha_j)):
    ax.axhline(y=alpha_j[i], color='gray', linestyle=':', xmax=(x_j[i] if i < len(x_j) else b)/b)
    ax.text(-0.5, alpha_j[i], r'$\alpha_{' + str(i) + '}$', va='center')
for i in range(len(x_j)):
    ax.axvline(x=x_j[i], color='gray', linestyle=':', ymax=(alpha_j[i]-alpha)/(beta-alpha) if i < len(alpha_j) else 1)
    if i < len(x_j)-1:
      ax.text(x_j[i], -0.2, r'$x_{' + str(i) + '}$', ha='center')

ax.set_xticks([a, b])
ax.set_xticklabels(['a', 'b'])
ax.set_yticks([alpha, beta])
ax.set_yticklabels([r'$\alpha$', r'$\beta$'])

ax.legend()
ax.set_ylim(alpha-0.5, beta+0.5)
ax.set_xlim(a-1, b+1)

plt.tight_layout()
plt.savefig('monotone_approx.png')