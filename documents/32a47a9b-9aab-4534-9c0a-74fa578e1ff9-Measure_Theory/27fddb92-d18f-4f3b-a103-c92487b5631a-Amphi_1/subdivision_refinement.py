import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(4, 4))

# Original step function
x_orig = [0, 2, 4]
y_orig = [2, 2, 2] # Corrected: y_orig must have the same length as x_orig for ax.step
ax.step(x_orig, y_orig, where='post', color='blue', linewidth=2)
ax.plot([0,2], [2,2], 'b-')
ax.plot([0,0], [0,2], 'b:')
ax.plot([2,2], [0,2], 'b:')
ax.text(1, 2.2, r'$c_n$', color='blue', ha='center')

# Refined subdivision
ax.plot([1, 1], [-0.5, 2.5], 'r-', linewidth=2)
ax.text(0, -0.2, r'$a_n$')
ax.text(2, -0.2, r'$a_{n+1}$')
ax.text(1, -0.2, r'$a''_{n+1}$', color='red')
ax.text(0.5, -0.6, r'$a''_{n}=a_n$')
ax.text(2, -0.6, r'$a''_{n+2}=a_{n+1}$')


ax.set_xlim(-0.5, 2.5)
ax.set_ylim(-1, 3)
ax.axhline(0, color='black', linewidth=0.5)
ax.set_xticks([])
ax.set_yticks([])
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.spines['left'].set_visible(False)
plt.tight_layout()
plt.savefig('subdivision_refinement.png')