import matplotlib.pyplot as plt
import numpy as np

plt.figure(figsize=(8, 6))

# Définir les segments horizontaux
segments_x = [[-4, -2], [-2, 0], [0, 1], [1, 3], [3, 5]]
segments_y = [0, 0.1, 0.5, 0.8, 1.0]

for i in range(len(segments_y)):
    plt.plot(segments_x[i], [segments_y[i], segments_y[i]], 'b-')

# Points de saut
jump_x = [-2, 0, 1, 3]
start_y = [0, 0.1, 0.5, 0.8] # valeurs avant le saut (points ouverts)
end_y = [0.1, 0.5, 0.8, 1.0] # valeurs après le saut (points fermés)

# Tracer les points ouverts (non inclus)
plt.scatter(jump_x, start_y, facecolors='none', edgecolors='b', s=80, zorder=5)
# Tracer les points fermés (inclus)
plt.scatter(jump_x, end_y, facecolors='b', edgecolors='b', s=80, zorder=5)

# Configuration du graphique
plt.xlabel('$x$')
plt.ylabel('$F_X(x)$')
plt.title('Fonction de Répartition $F_X(x)$')
plt.grid(True, linestyle='--', alpha=0.6)
plt.xticks(np.arange(-4, 6, 1))
plt.yticks(np.arange(0, 1.1, 0.1))
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.ylim(-0.1, 1.1)
plt.xlim(-4, 5)
plt.tight_layout()

plt.savefig('cdf_plot.png')