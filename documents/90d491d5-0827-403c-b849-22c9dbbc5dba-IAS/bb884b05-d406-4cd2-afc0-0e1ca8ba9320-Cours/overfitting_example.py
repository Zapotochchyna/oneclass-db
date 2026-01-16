import numpy as np
import matplotlib.pyplot as plt

# True function
def true_fun(X):
    return np.sin(1.5 * np.pi * X)

np.random.seed(0)

n_samples_train = 15
n_samples_test = 100

X_train = np.sort(np.random.rand(n_samples_train))
y_train = true_fun(X_train) + np.random.randn(n_samples_train) * 0.1

X_test = np.linspace(0, 1, n_samples_test)
y_test = true_fun(X_test)

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# N = 15
polynomial_features = PolynomialFeatures(degree=9, include_bias=False)
linear_regression = LinearRegression()
pipeline = Pipeline([("polynomial_features", polynomial_features),
                     ("linear_regression", linear_regression)])
pipeline.fit(X_train[:, np.newaxis], y_train)

ax1.plot(X_test, pipeline.predict(X_test[:, np.newaxis]), label="Model prediction", color='r')
ax1.plot(X_test, y_test, label="Ground Truth (true model)", color='g')
ax1.scatter(X_train, y_train, edgecolor='b', s=20, label="training data")
ax1.set_xlabel("x")
ax1.set_ylabel("t")
ax1.set_xlim((0, 1))
ax1.set_ylim((-1.5, 1.5))
ax1.set_title("N = 15")
ax1.legend()

# N = 100
X_train_100 = np.sort(np.random.rand(100))
y_train_100 = true_fun(X_train_100) + np.random.randn(100) * 0.1
pipeline.fit(X_train_100[:, np.newaxis], y_train_100)

ax2.plot(X_test, pipeline.predict(X_test[:, np.newaxis]), label="Model prediction", color='r')
ax2.plot(X_test, y_test, label="Ground Truth (true model)", color='g')
ax2.scatter(X_train_100, y_train_100, edgecolor='b', s=20, facecolors='none', label="training data")
ax2.set_xlabel("x")
ax2.set_ylabel("t")
ax2.set_xlim((0, 1))
ax2.set_ylim((-1.5, 1.5))
ax2.set_title("N = 100")

plt.tight_layout()
plt.savefig('overfitting_example.png')