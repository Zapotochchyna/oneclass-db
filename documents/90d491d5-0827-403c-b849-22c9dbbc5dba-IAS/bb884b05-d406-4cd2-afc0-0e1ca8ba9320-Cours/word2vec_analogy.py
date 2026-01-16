import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots()

points = {
    "Man": (1, 1),
    "Woman": (3, 1),
    "King": (1.5, 3),
    "Queen": (3.5, 3)
}

for name, (x, y) in points.items():
    ax.text(x, y, name, ha='center', va='bottom', fontsize=12)

# Man -> King (blue)
ax.arrow(points["Man"][0], points["Man"][1], 
         points["King"][0] - points["Man"][0], points["King"][1] - points["Man"][1],
         head_width=0.1, head_length=0.2, fc='blue', ec='blue')
# Woman -> Queen (blue)
ax.arrow(points["Woman"][0], points["Woman"][1],
         points["Queen"][0] - points["Woman"][0], points["Queen"][1] - points["Woman"][1],
         head_width=0.1, head_length=0.2, fc='blue', ec='blue')

# Man -> Woman (red)
ax.arrow(points["Man"][0], points["Man"][1],
         points["Woman"][0] - points["Man"][0], points["Woman"][1] - points["Man"][1],
         head_width=0.1, head_length=0.2, fc='red', ec='red')

# King -> Queen (red)
ax.arrow(points["King"][0], points["King"][1],
         points["Queen"][0] - points["King"][0], points["Queen"][1] - points["King"][1],
         head_width=0.1, head_length=0.2, fc='red', ec='red')

ax.set_xlim(0, 5)
ax.set_ylim(0, 4)
ax.set_xticks([])
ax.set_yticks([])
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False)
ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False)

plt.tight_layout()
plt.savefig('word2vec_analogy.png')