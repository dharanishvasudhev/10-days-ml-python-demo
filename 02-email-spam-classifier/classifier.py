"""Minimal Naive Bayes spam classifier."""
import math
from collections import Counter

SAMPLES = [
    ('win free cash prize now', 'spam'),
    ('urgent claim your free reward', 'spam'),
    ('limited offer free gift card', 'spam'),
    ('meeting moved to 3pm tomorrow', 'ham'),
    ('please review the project report', 'ham'),
    ('lunch together after class', 'ham'),
]

def predict(text):
    counts = {'spam': Counter(), 'ham': Counter()}
    totals = {'spam': 0, 'ham': 0}
    vocab = set()
    for msg, label in SAMPLES:
        words = msg.lower().split()
        counts[label].update(words)
        totals[label] += len(words)
        vocab.update(words)
    v = len(vocab)
    scores = {}
    for label in ('spam', 'ham'):
        score = 0.0
        for w in text.lower().split():
            score += math.log((counts[label][w] + 1) / (totals[label] + v))
        scores[label] = score
    return max(scores, key=scores.get)

if __name__ == '__main__':
    for msg in ['free cash offer', 'project meeting tomorrow']:
        print(f'{msg!r} -> {predict(msg)}')
