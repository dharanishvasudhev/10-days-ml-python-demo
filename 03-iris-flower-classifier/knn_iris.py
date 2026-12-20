"""Pure-Python KNN classifier on sample Iris measurements."""
import math
from collections import Counter

TRAIN = [
    ((5.1, 3.5, 1.4, 0.2), 'setosa'),
    ((4.9, 3.0, 1.4, 0.2), 'setosa'),
    ((7.0, 3.2, 4.7, 1.4), 'versicolor'),
    ((6.4, 3.2, 4.5, 1.5), 'versicolor'),
    ((6.3, 3.3, 6.0, 2.5), 'virginica'),
    ((5.8, 2.7, 5.1, 1.9), 'virginica'),
]

def knn_predict(sample, k=3):
    dists = sorted(
        (math.sqrt(sum((a - b) ** 2 for a, b in zip(sample, x))), label)
        for x, label in TRAIN
    )
    return Counter(label for _, label in dists[:k]).most_common(1)[0][0]

if __name__ == '__main__':
    print('Prediction:', knn_predict((5.0, 3.4, 1.5, 0.2)))
