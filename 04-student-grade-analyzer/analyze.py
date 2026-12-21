"""Grade summary statistics generator."""
import statistics

GRADES = {
    'Aarav': 88, 'Diya': 94, 'Kabir': 72,
    'Meera': 91, 'Rohan': 65, 'Sneha': 83,
}

def letter_grade(score):
    if score >= 90: return 'A'
    if score >= 80: return 'B'
    if score >= 70: return 'C'
    return 'D'

if __name__ == '__main__':
    scores = list(GRADES.values())
    print(f'Mean: {statistics.mean(scores):.2f} | Median: {statistics.median(scores):.2f}')
    top = max(GRADES, key=GRADES.get)
    print(f'Top student: {top} ({GRADES[top]})')
    for name, score in GRADES.items():
        print(f'  {name:<8}: {score} ({letter_grade(score)})')
