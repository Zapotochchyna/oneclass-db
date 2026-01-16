import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return - (x - 1.5)**2 + 3

x = np.linspace(0, 3, 100)
y = f(x)

a_j0, a_j0_1 = 0.5, 2.5
c = 1.5

m_j0 = np.min(f(np.linspace(a_j0, a_j0_1, 50)))
alpha_j0 = np.min(f(np.linspace(a_j0, c, 50)))
beta_j0 = np.min(f(np.linspace(c, a_j0_1, 50)))

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x, y, 'b-', label='f(x)')

# Original interval rectangle
ax.add_patch(plt.Rectangle((a_j0, 0), a_j0_1 - a_j0, m_j0, color='red', alpha=0.3, label=r'$m_{j_0} \times (a_{j_0+1}-a_{j_0})$'))

# Refined interval rectangles
ax.add_patch(plt.Rectangle((a_j0, 0), c - a_j0, alpha_j0, color='green', alpha=0.5, label=r'$\alpha_{j_0} \times (c-a_{j_0})$'))
ax.add_patch(plt.Rectangle((c, 0), a_j0_1 - c, beta_j0, color='green', alpha=0.5, label=r'$\beta_{j_0} \times (a_{j_0+1}-c)$'))

ax.set_xticks([a_j0, c, a_j0_1])
ax.set_xticklabels([r'$a_{j_0}$', r'$c$', r'$a_{j_0+1}$'])
ax.axvline(x=c, color='gray', linestyle='--')

ax.annotate(r'$m_{j_0}$', xy=(a_j0, m_j0), xytext=(-20,0), textcoords='offset points', arrowprops=dict(arrowstyle="->"))
ax.annotate(r'$\alpha_{j_0}$', xy=(a_j0, alpha_j0), xytext=(-20,-15), textcoords='offset points', arrowprops=dict(arrowstyle="->"))
ax.annotate(r'$\beta_{j_0}$', xy=(c, beta_j0), xytext=(10,-15), textcoords='offset points', arrowprops=dict(arrowstyle="->"))

ax.legend()
plt.ylim(0, 3.5)
plt.title('Raffinement de subdivision et sommes de Darboux inférieures')
plt.savefig('darbou_refinement.png')