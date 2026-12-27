"""Evaluate password strength against common security rules."""
import re

def check_strength(pw):
    checks = {
        'Length >= 10': len(pw) >= 10,
        'Uppercase letter': bool(re.search(r'[A-Z]', pw)),
        'Lowercase letter': bool(re.search(r'[a-z]', pw)),
        'Digit': bool(re.search(r'\d', pw)),
        'Symbol': bool(re.search(r'[^A-Za-z0-9]', pw)),
    }
    score = sum(checks.values())
    rating = 'Strong' if score == 5 else 'Moderate' if score >= 3 else 'Weak'
    return rating, score, [k for k, ok in checks.items() if not ok]

if __name__ == '__main__':
    for sample in ['abc123', 'Hello2026!', 'S3cure#Pass2026']:
        rating, score, missing = check_strength(sample)
        print(f'{sample:<16} -> {rating} ({score}/5) missing={missing}')
