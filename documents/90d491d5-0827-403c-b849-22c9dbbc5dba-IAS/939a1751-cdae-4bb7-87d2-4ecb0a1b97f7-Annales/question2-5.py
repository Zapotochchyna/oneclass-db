import numpy as np
import matplotlib.pyplot as plt

# setup from previous questions
np.random.seed(3)
N=100
D=5
X = np.random.random((N,D))
Y = np.random.random(N)

def fw(w,x):
    return x@w

def gradient_de_J(w, X, Y):
    N = X.shape[0]
    return 1/N * (fw(w,X)-Y)**3 @ X

def initialiser_w(D):
    return np.random.normal(0,D**-0.5, D)

def valeur_de_J(w,X,Y):
    N = X.shape[0]
    return 1/(4*N) * ((fw(w,X)-Y)**4).sum()

def fit2(X, Y, eta, ITERMAX):
    D = X.shape[1]
    w = initialiser_w(D)
    valeurs_de_J = np.zeros(ITERMAX)
    deplacements_de_J = np.zeros(ITERMAX)
    for i in range(ITERMAX):
        delta = eta*gradient_de_J(w, X, Y)
        w -= delta
        valeurs_de_J[i] = valeur_de_J(w,X,Y)
        deplacements_de_J[i] = np.linalg.norm(delta)
    return w, valeurs_de_J, deplacements_de_J

# Run with specific parameters and plot
eta = 0.01
ITERMAX = 30000
np.random.seed(3)
w, valeurs_de_J, deplacements_de_J = fit2(X, Y, eta, ITERMAX)

plt.figure()
plt.plot(valeurs_de_J, label='J')
plt.plot(deplacements_de_J, label='deltas')
plt.loglog()
plt.legend()
plt.title("suivi de la descente de gradient")
plt.xlabel("Itérations")
plt.ylabel("Valeur")
plt.savefig("question2-5.png")