import matplotlib.pyplot as plt
import numpy as np

# Enable LaTeX rendering for text and set font
plt.rcParams['text.usetex'] = True
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Computer Modern Roman']

fig, ax = plt.subplots(figsize=(8, 6))

# Vecteurs propres (on choisit y=1 pour chaque)
v1 = np.array([1, 1])
v2 = np.array([2, 1])

# Application de la matrice A
# Av1 = 2 * v1
# Av2 = 3 * v2
Av1 = 2 * v1
Av2 = 3 * v2

# Origine
origin = np.array([0, 0])

# Dessiner les vecteurs
ax.arrow(*origin, *v1, head_width=0.2, head_length=0.3, fc='blue', ec='blue', length_includes_head=True)
ax.text(v1[0] + 0.2, v1[1], r'$v_1 = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$', color='blue', fontsize=12)

ax.arrow(*origin, *v2, head_width=0.2, head_length=0.3, fc='green', ec='green', length_includes_head=True)
ax.text(v2[0] + 0.2, v2[1], r'$v_2 = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$', color='green', fontsize=12)

# Dessiner les vecteurs transformés
ax.arrow(*origin, *Av1, head_width=0.2, head_length=0.3, fc='cornflowerblue', ec='cornflowerblue', linestyle='--', length_includes_head=True)
ax.text(Av1[0] + 0.2, Av1[1], r'$Av_1 = \begin{pmatrix} 2 \\ 2 \end{pmatrix}$', color='cornflowerblue', fontsize=12)

ax.arrow(*origin, *Av2, head_width=0.2, head_length=0.3, fc='lightgreen', ec='lightgreen', linestyle='--', length_includes_head=True)
ax.text(Av2[0] + 0.2, Av2[1] - 0.2, r'$Av_2 = \begin{pmatrix} 6 \\ 3 \end{pmatrix}$', color='lightgreen', fontsize=12)

# Configuration du graphe
ax.set_xlim(0, 7)
ax.set_ylim(0, 4)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Visualisation des vecteurs propres de A')
ax.grid(True)
ax.axhline(0, color='black',linewidth=0.5)
ax.axvline(0, color='black',linewidth=0.5)
ax.set_aspect('equal', adjustable='box')

plt.savefig('eigenvectors_visualization.png', bbox_inches='tight')