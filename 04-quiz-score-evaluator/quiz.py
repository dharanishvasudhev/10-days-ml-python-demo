key, ans = list('ABCDC'), list('ABCCD')
score = sum(a == b for a, b in zip(key, ans))
print(f'Score: {score}/{len(key)}')
