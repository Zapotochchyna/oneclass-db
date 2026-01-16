import matplotlib.pyplot as plt
import numpy as np

# Generate synthetic data
np.random.seed(0)
X = 2 * np.random.rand(100, 1)
y = 4 + 3 * X + np.random.randn(100, 1)
X_b = np.c_[np.ones((100, 1)), X]  # add x0 = 1 to each instance

def plot_gradient_descent(eta, ax):
    theta = np.random.randn(2, 1)
    ax.plot(X, y, "b.")
    n_iterations = 10
    
    for iteration in range(n_iterations):
        if iteration < 10:
            y_predict = X_b.dot(theta)
            ax.plot(X, y_predict, "r-", alpha=iteration/n_iterations + 0.1)
        
        gradients = 2/100 * X_b.T.dot(X_b.dot(theta) - y)
        theta = theta - eta * gradients
        
    y_predict = X_b.dot(theta)
    ax.plot(X, y_predict, "r-") # final line
    ax.set_xlabel("$x_1$")
    if eta == 0.02:
        ax.set_ylabel("$y$", rotation=0)
    ax.set_title(f"$\\eta = {eta}$")
    ax.axis([0, 2, 0, 15])

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
plot_gradient_descent(0.02, axes[0])
plot_gradient_descent(0.1, axes[1])
plot_gradient_descent(0.5, axes[2])

plt.tight_layout()
plt.savefig('gradient_descent_steps.png')