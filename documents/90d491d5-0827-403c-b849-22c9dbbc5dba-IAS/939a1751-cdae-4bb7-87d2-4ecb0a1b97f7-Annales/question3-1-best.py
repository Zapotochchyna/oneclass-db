import numpy as np
import matplotlib.pyplot as plt
import sklearn.datasets
import sklearn.model_selection
import sklearn.svm

# Data setup
X, Y = sklearn.datasets.load_digits(n_class=10, return_X_y=True)
X_trainval, X_test, Y_trainval, Y_test = sklearn.model_selection.train_test_split(
    X, Y, test_size=0.2, random_state=7
)

# Cross-validation loop
plage_de_valeurs_pour_C = np.logspace(-6, 2, num=9)
nombreDePlisDeCV = 5
all_train_scores = []
all_valid_scores = []

for i, C in enumerate(plage_de_valeurs_pour_C):
    monModele = sklearn.svm.LinearSVC(C=C, max_iter=2000, dual=False, tol=1e-3)
    myCV = sklearn.model_selection.cross_validate(
        monModele,
        X_trainval,
        Y_trainval,
        cv=nombreDePlisDeCV,
        return_train_score=True
    )
    all_train_scores.append(myCV['train_score'])
    all_valid_scores.append(myCV['test_score'])

trainScore = np.array(all_train_scores)
validScore = np.array(all_valid_scores)

# Plotting
plt.figure()
plt.errorbar(plage_de_valeurs_pour_C, np.mean(trainScore, axis=1), yerr=np.std(trainScore, axis=1), label='train score')
plt.errorbar(plage_de_valeurs_pour_C, np.mean(validScore, axis=1), yerr=np.std(validScore, axis=1), label='valid score')
plt.xlabel(r"$C$")
plt.ylabel("scores")
plt.legend()
plt.ylim([0.75, 1.01])
plt.axhline(1, c='k', ls='--')
plt.semilogx()
plt.title("Scores en fonction de l'hyper-paramètre C")
plt.grid(True, which="both", ls="-", alpha=0.5)

# Affichage du meilleur point
linear_valid_score = np.mean(validScore, axis=1)
bestIndex = np.argmax(linear_valid_score)
bestC = plage_de_valeurs_pour_C[bestIndex]
plt.plot(bestC, linear_valid_score[bestIndex], marker='X', markersize=10, color='green', markeredgewidth=2, label='Meilleur C')

plt.savefig("question3-1-best.png")