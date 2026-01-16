import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

x = np.linspace(0, 10, 200)
y = np.sin(x/2) + 0.1*x + 1

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x, y, 'b-', label=r'$f(x)$')

# Original interval
a_j0, a_j01 = 2, 8
M_j0 = np.max(y[(x >= a_j0) & (x < a_j01)])
rect_orig = patches.Rectangle((a_j0, 0), a_j01 - a_j0, M_j0, linewidth=1, edgecolor='r', facecolor='r', alpha=0.3)
ax.add_patch(rect_orig)
ax.text((a_j0+a_j01)/2, M_j0+0.1, r'$M_{j_0}$', color='r', ha='center')

# Refinement point
c = 5
ax.axvline(c, color='k', linestyle='--')

# New rectangles
alpha_j0 = np.max(y[(x >= a_j0) & (x < c)])
beta_j0 = np.max(y[(x >= c) & (x < a_j01)])
rect_alpha = patches.Rectangle((a_j0, 0), c - a_j0, alpha_j0, linewidth=1, edgecolor='g', facecolor='g', alpha=0.5)
rect_beta = patches.Rectangle((c, 0), a_j01 - c, beta_j0, linewidth=1, edgecolor='g', facecolor='g', alpha=0.5)
ax.add_patch(rect_alpha)
ax.add_patch(rect_beta)

ax.text((a_j0+c)/2, alpha_j0+0.1, r'$\alpha_{j_0}$', color='g', ha='center')
ax.text((c+a_j01)/2, beta_j0+0.1, r'$\beta_{j_0}$', color='g', ha='center')

ax.set_xticks([a_j0, c, a_j01])
ax.set_xticklabels([r'$a_{j_0}$', r'$c$', r'$a_{j_0+1}$'])
ax.set_yticks([])
ax.set_ylim(0, M_j0 + 0.5)
plt.title(r'Raffinement d\'une subdivision')
plt.tight_layout()
plt.savefig('darbox_refinement.png')