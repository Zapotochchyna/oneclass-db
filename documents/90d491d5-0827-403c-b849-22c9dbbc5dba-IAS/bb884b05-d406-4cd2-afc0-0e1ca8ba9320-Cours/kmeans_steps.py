import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans

# Create dataset
X, y = make_blobs(n_samples=400, centers=2, cluster_std=0.6, random_state=0)

# Initial centroids
initial_centroids = np.array([[-1, 1], [-1, -1]])

fig, axes = plt.subplots(3, 3, figsize=(10, 10))
axes = axes.ravel()
titles = ['(a) Initial', '(b) E-step 1', '(c) M-step 1', 
          '(d) E-step 2', '(e) M-step 2', '(f) E-step 3', 
          '(g) M-step 3', '(h) E-step 4', '(i) M-step 4 (Converged)']
colors = ['blue', 'red']

centroids = np.copy(initial_centroids)
for i in range(9):
    ax = axes[i]
    
    # Plot data points with current colors
    if i == 0:
        ax.scatter(X[:, 0], X[:, 1], color='lime', s=10)
    else:
        # E-step or M-step plot
        distances = np.sqrt(((X - centroids[:, np.newaxis])**2).sum(axis=2))
        labels = np.argmin(distances, axis=0)
        
        for k in range(2):
            ax.scatter(X[labels == k, 0], X[labels == k, 1], color=colors[k], s=10)

    # Plot centroids
    ax.scatter(centroids[:, 0], centroids[:, 1], marker='x', s=100, color=['blue', 'red'])

    ax.set_title(titles[i])
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)

    # Alternate E and M steps
    # E-step: Assign points to clusters (labels are calculated above)
    distances = np.sqrt(((X - centroids[:, np.newaxis])**2).sum(axis=2))
    labels = np.argmin(distances, axis=0)

    if i % 2 == 0 and i > 0: # M-step
        # M-step: Update centroids
        new_centroids = np.array([X[labels == k].mean(axis=0) for k in range(2)])
        centroids = new_centroids

    # Draw separating line for visualization
    if i > 0:
        midpoint = (centroids[0] + centroids[1]) / 2
        direction = centroids[1] - centroids[0]
        perp_direction = np.array([-direction[1], direction[0]])
        
        line_points = np.array([midpoint - 2 * perp_direction, midpoint + 2 * perp_direction])
        ax.plot(line_points[:, 0], line_points[:, 1], 'm-')

plt.tight_layout()
plt.savefig('kmeans_steps.png')