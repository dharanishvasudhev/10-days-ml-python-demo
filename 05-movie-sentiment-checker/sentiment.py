"""Simple positive/negative sentiment scorer for movie reviews."""

POS = {'great', 'amazing', 'love', 'brilliant', 'good', 'fun', 'excellent'}
NEG = {'boring', 'bad', 'worst', 'terrible', 'slow', 'awful', 'poor'}

def analyze(review):
    words = [w.strip('.,!?').lower() for w in review.split()]
    score = sum((1 if w in POS else -1 if w in NEG else 0) for w in words)
    label = 'Positive' if score > 0 else 'Negative' if score < 0 else 'Neutral'
    return score, label

if __name__ == '__main__':
    for r in ['Amazing story and great acting!', 'Slow, boring, and awful ending.']:
        score, label = analyze(r)
        print(f'{label} ({score:+d}): {r}')
