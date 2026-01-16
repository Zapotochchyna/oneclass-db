import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

a, b = 0, 10
sigma = [0, 2, 3, 5, 8, 10]
c = [1.5, -1, 2, 0.5, 1]

fig, ax = plt.subplots(figsize=(8, 4))
ax.axhline(0, color='black', lw=0.5)
ax.axvline(0, color='black', lw=0.5)

# Plot the step function
x_vals = []
y_vals = []
for i in range(len(sigma) - 1):
    x_vals.extend([sigma[i], sigma[i+1]])
    y_vals.extend([c[i], c[i]])
    
    # Add rectangle patches
    rect = patches.Rectangle((sigma[i], 0), sigma[i+1]-sigma[i], c[i], 
                             linewidth=1, edgecolor='r', facecolor='b' if c[i]<0 else 'g', alpha=0.3)
    ax.add_patch(rect)
    
    # Add labels
    ax.text((sigma[i] + sigma[i+1])/2, -0.5, f'$R_{i}$', ha='center')

# Draw the function line
for i in range(len(sigma) - 1):
    ax.plot([sigma[i], sigma[i+1]], [c[i], c[i]], 'b-')
    ax.plot(sigma[i], c[i], 'bo', markerfacecolor='white')
    if i > 0 and c[i] != c[i-1]:
      ax.plot(sigma[i], c[i-1], 'bo', markerfacecolor='blue')

ax.plot(sigma[-1], c[-1], 'bo', markerfacecolor='white')

# Set labels and title
ax.set_xticks(sigma)
ax.set_xticklabels([f'$a=a_0$', '$a_1$', '$a_2$', '$a_3$', '$a_{N-1}$', '$a_N=b$'])
ax.set_yticks(np.arange(-1, 2.5, 0.5))
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title('Intégrale de Riemann pour une fonction en escalier')
ax.grid(True, linestyle='--', alpha=0.6)

plt.text(1, -2, r'$\int_{[a,b]} f = R_0 + R_1 - R_2 + \dots + R_{N-1}$', fontsize=12)
plt.tight_layout()
plt.savefig('riemann_step.png')