import matplotlib.pyplot as plt
import matplotlib.patches as patches

def plot_kfold(ax, n_splits):
    ax.set_yticks(range(n_splits))
    ax.set_yticklabels([f'Iteration {i+1}' for i in range(n_splits)])
    ax.set_xticks([])
    ax.set_xlim(0, n_splits)
    ax.invert_yaxis()
    
    for i in range(n_splits):
        for j in range(n_splits):
            color = 'lightcoral' if i == j else 'lightgreen'
            text = 'Valid.' if i == j else 'Train'
            rect = patches.Rectangle((j, i + 0.1), 1, 0.8, linewidth=1, edgecolor='black', facecolor=color)
            ax.add_patch(rect)
            ax.text(j + 0.5, i + 0.5, text, ha='center', va='center')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_visible(False)
    
fig, ax = plt.subplots(figsize=(8, 4))
plot_kfold(ax, 5)
plt.title('Cross-Validation K-fold (Nfold=5)')
plt.savefig('cross_validation.png')