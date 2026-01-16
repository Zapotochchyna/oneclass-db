import matplotlib.pyplot as plt
import numpy as np

dataset_size = np.arange(50, 500)
# Example curves, not from real training
training_error = 0.5 + 20 / (dataset_size)
testing_error = 0.8 + 25 / np.sqrt(dataset_size)

plt.figure(figsize=(8, 6))
plt.plot(dataset_size, testing_error, 'b-', label='Testing Error')
plt.plot(dataset_size, training_error, 'g-', label='Training Error')

# Overfitting
idx = 50
plt.vlines(x=dataset_size[idx], ymin=training_error[idx], ymax=testing_error[idx], color='r', linestyle='--', label='Overfitting')
plt.annotate('', xy=(dataset_size[idx], testing_error[idx]), xytext=(dataset_size[idx], testing_error[idx]+0.3),
             arrowprops=dict(facecolor='red', shrink=0.05))
plt.annotate('', xy=(dataset_size[idx], training_error[idx]), xytext=(dataset_size[idx], training_error[idx]-0.3),
             arrowprops=dict(facecolor='red', shrink=0.05))
plt.text(dataset_size[idx]+5, (training_error[idx]+testing_error[idx])/2, 'Overfitting', color='red')

# Performance
idx = 200
plt.vlines(x=dataset_size[idx], ymin=0, ymax=testing_error[idx], color='purple', linestyle='-')
plt.annotate('', xy=(dataset_size[idx]-30, testing_error[idx]/2), xytext=(dataset_size[idx]+30, testing_error[idx]/2),
             arrowprops=dict(arrowstyle='<->', color='purple'))
plt.text(dataset_size[idx], testing_error[idx]/2 - 0.1, 'Performance', color='purple', ha='center')

plt.xlabel('Dataset Size')
plt.ylabel('Error')
plt.title('Learning Curve')
plt.legend()
plt.ylim(0, 4)
plt.yticks([])
plt.grid(True)
plt.savefig('learning_curve.png')