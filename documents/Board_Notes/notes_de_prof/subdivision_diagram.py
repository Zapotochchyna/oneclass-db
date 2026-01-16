import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(8, 1))
ax.set_xlim(0, 10)
ax.set_ylim(-0.1, 0.1)
ax.set_yticks([])
ax.set_xticks([])

a_vals = [1, 2.5, 3.5, 4.5, 5.5, 7, 9]
labels = ['a = a_0', 'a_1', 'a_2', 'a_3', 'a_4', 'a_{N-1}', 'a_N = b']

for i, x in enumerate(a_vals):
    ax.plot([x, x], [-0.05, 0.05], 'k-')
    ax.text(x, -0.1, labels[i], ha='center', va='top')
    ax.plot(x, 0, 'k|', ms=10) # Tick mark

# Draw horizontal line
ax.plot([a_vals[0], a_vals[-1]], [0, 0], 'k-')

# Add 'h' arrow
arrow_start = (a_vals[2] + a_vals[3]) / 2 - 0.5
arrow_end = (a_vals[2] + a_vals[3]) / 2 + 0.5
ax.annotate('', xy=(arrow_end, 0.07), xytext=(arrow_start, 0.07),
            arrowprops=dict(arrowstyle='<->', color='black'))
ax.text((arrow_start + arrow_end) / 2, 0.09, 'h', ha='center', va='bottom')

ax.set_title('Subdivision de [a,b]')
plt.axis('off')
plt.savefig('subdivision_diagram.png', bbox_inches='tight')
plt.close(fig)