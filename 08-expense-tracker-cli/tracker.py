"""Simple category-based expense summarizer."""
from collections import defaultdict

EXPENSES = [
    ('Food', 180), ('Transport', 60), ('Books', 350),
    ('Food', 120), ('Transport', 45), ('Coffee', 90),
]

def summarize(items):
    totals = defaultdict(float)
    for cat, amt in items:
        totals[cat] += amt
    return dict(totals)

if __name__ == '__main__':
    summary = summarize(EXPENSES)
    for cat, total in sorted(summary.items(), key=lambda kv: kv[1], reverse=True):
        print(f'{cat:<12}: Rs {total:.2f}')
    print(f'Total       : Rs {sum(summary.values()):.2f}')
