import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

x_func = np.linspace(0, 10, 200)
y_func = np.sin(x_func/2) + 0.1*x_func + 1.5

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x_func, y_func, 'k-', label=r'$f(x)$')

# Interval
a, b = 2, 8
sub_x = x_func[(x_func >= a) & (x_func <= b)]
sub_y = y_func[(x_func >= a) & (x_func <= b)]

# D-
m_j = np.min(sub_y)
rect_d_minus = patches.Rectangle((a, 0), b - a, m_j, linewidth=1, edgecolor='b', facecolor='b', alpha=0.3)
ax.add_patch(rect_d_minus)

# D+
M_j = np.max(sub_y)
rect_d_plus = patches.Rectangle((a, 0), b - a, M_j, linewidth=1, edgecolor='r', facecolor='r', alpha=0.3, hatch='/')
ax.add_patch(rect_d_plus)

# R
x_j = 5
f_xj = np.interp(x_j, x_func, y_func)
rect_r = patches.Rectangle((a, 0), b-a, f_xj, linewidth=1, edgecolor='g', facecolor='g', alpha=0.3, hatch='\\')
ax.add_patch(rect_r)
ax.plot(x_j, f_xj, 'go')
ax.vlines(x_j, 0, f_xj, color='g', linestyle='--')

ax.set_xticks([a, x_j, b])
ax.set_xticklabels([r'$a_j$', r'$x_j$', r'$a_{j+1}$'])
ax.set_yticks([])
ax.set_ylim(0, np.max(y_func) + 0.5)

ax.text(10.5, m_j, r'$D_-(f,\sigma)$', color='b', va='center')
ax.text(10.5, f_xj, r'$\mathcal{R}(f,\sigma,x)$', color='g', va='center')
ax.text(10.5, M_j, r'$D_+(f,\sigma)$', color='r', va='center')

plt.title(r'$D_-(f,\sigma) \leq \mathcal{R}(f,\sigma,x) \leq D_+(f,\sigma)$')
plt.tight_layout()
plt.savefig('riemann_sum.png')